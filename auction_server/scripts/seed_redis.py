import asyncio
import json
import os

from pathlib import Path
from redis.asyncio import Redis


BASE_DIR = Path(__file__).resolve().parents[1]
SEED_DIR = BASE_DIR / "seed"

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)


def load_json(filename: str) -> dict:
    with open(SEED_DIR / filename) as file:
        return json.load(file)


async def seed_redis():
    redis = Redis.from_url(
        REDIS_URL,
        decode_responses=True
    )

    try:
        apps = load_json("apps.json")
        bidders = load_json("bidders.json")

        async with redis.pipeline(transaction=True) as pipe:

            for app_id, config in apps.items():
                pipe.set(
                    f"config:app:{app_id}",
                    json.dumps(config)
                )

            for bidder_id, config in bidders.items():
                pipe.set(
                    f"config:bidder:{bidder_id}",
                    json.dumps(config)
                )

            await pipe.execute()

        print(f"Seeded {len(apps)} applications")
        print(f"Seeded {len(bidders)} bidders")

    finally:
        await redis.aclose()


if __name__ == "__main__":
    asyncio.run(seed_redis())