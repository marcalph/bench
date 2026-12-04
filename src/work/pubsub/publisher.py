import asyncio
import itertools
import os

import grpc

import pubsub_pb2 as pb
import pubsub_pb2_grpc


def snapshot(seq):
    return pb.Event(
        world_snapshot=pb.WorldSnapshot(
            sequence_number=seq,
            entities=[
                pb.Entity(
                    entity_id="unit-1",
                    kind=pb.ENTITY_KIND_UNIT,
                    battery_percent=100 - seq,
                ),
                pb.Entity(entity_id="track-1", kind=pb.ENTITY_KIND_TRACK),
            ],
        )
    )


def engage():
    return pb.Event(
        operator_request=pb.OperatorRequest(
            asset_entity_id="unit-1", target_entity_id="track-1"
        )
    )


async def main():
    async with grpc.aio.insecure_channel(
        os.environ.get("BROKER", "broker:50051")
    ) as channel:
        stub = pubsub_pb2_grpc.PubSubStub(channel)
        for seq in itertools.count():
            await stub.Publish(snapshot(seq), wait_for_ready=True)
            print("sent snapshot", seq, flush=True)
            if seq % 5 == 4:
                await stub.Publish(engage())
                print("sent engage", flush=True)
            await asyncio.sleep(0.05)


asyncio.run(main())
