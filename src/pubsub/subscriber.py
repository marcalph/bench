import asyncio
import os

import grpc

import pubsub_pb2 as pb
import pubsub_pb2_grpc


def names(var, prefix, enum):
    return [
        enum.Value(prefix + n.strip().upper())
        for n in os.environ.get(var, "").split(",")
        if n.strip()
    ]


def show(event):
    kind = event.WhichOneof("payload")
    if kind == "world_snapshot":
        snap = event.world_snapshot
        return f"snapshot {snap.sequence_number}: " + ", ".join(
            f"{e.entity_id}({pb.EntityKind.Name(e.kind)})" for e in snap.entities
        )
    request = event.operator_request
    return f"operator request: {request.asset_entity_id} -> {request.target_entity_id}"


async def main():
    request = pb.SubscribeRequest(
        topics=names("TOPICS", "TOPIC_", pb.Topic),
        entity_kinds=names("KINDS", "ENTITY_KIND_", pb.EntityKind),
    )
    async with grpc.aio.insecure_channel(
        os.environ.get("BROKER", "broker:50051")
    ) as channel:
        stub = pubsub_pb2_grpc.PubSubStub(channel)
        async for event in stub.Subscribe(request, wait_for_ready=True):
            print(show(event), flush=True)


asyncio.run(main())
