import asyncio
import logging

import grpc

import pubsub_pb2
import pubsub_pb2_grpc


def topic_of(event):
    return pubsub_pb2.Topic.Value("TOPIC_" + event.WhichOneof("payload").upper())


def filter_entities(event, kinds):
    """Return a copy of a snapshot that keeps only the entities of `kinds`."""
    if not kinds or event.WhichOneof("payload") != "world_snapshot":
        return event
    out = pubsub_pb2.Event()
    out.CopyFrom(event)
    del out.world_snapshot.entities[:]
    out.world_snapshot.entities.extend(
        e for e in event.world_snapshot.entities if e.kind in kinds
    )
    return out


class Broker(pubsub_pb2_grpc.PubSubServicer):
    def __init__(self):
        # one (topics, entity_kinds, queue) for each subscriber
        self.subs = set()

    async def Publish(self, event, context):
        topic = topic_of(event)
        for topics, kinds, queue in list(self.subs):
            if topics and topic not in topics:
                continue
            try:
                queue.put_nowait(filter_entities(event, kinds))
            except asyncio.QueueFull:
                logging.warning("queue full, dropped %s", pubsub_pb2.Topic.Name(topic))
        return pubsub_pb2.Ack()

    async def Subscribe(self, request, context):
        sub = (
            frozenset(request.topics),
            frozenset(request.entity_kinds),
            asyncio.Queue(maxsize=100),
        )
        self.subs.add(sub)
        logging.info("added (%d subscribers)", len(self.subs))
        try:
            while True:
                yield await sub[2].get()
        finally:  # runs when the client disconnects (the task is cancelled)
            self.subs.discard(sub)
            logging.info("removed (%d subscribers)", len(self.subs))


async def serve():
    server = grpc.aio.server()
    pubsub_pb2_grpc.add_PubSubServicer_to_server(Broker(), server)
    server.add_insecure_port("[::]:50051")
    await server.start()
    logging.info("broker listening on 50051")
    await server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(serve())
