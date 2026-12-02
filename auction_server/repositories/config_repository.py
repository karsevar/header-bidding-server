from redis.asyncio import Redis

from auction_server.models.config import (
    AppConfig,
    GlobalBidderConfig
)


class ConfigRepository:

    def __init__(self, redis: Redis):
        self.redis = redis

    async def get_app(
        self,
        app_id: str
    ) -> AppConfig | None:

        data = await self.redis.get(
            f"config:app:{app_id}"
        )

        if data is None:
            return None

        return AppConfig.model_validate_json(data)

    async def get_bidder(
        self,
        bidder_id: str
    ) -> GlobalBidderConfig | None:

        data = await self.redis.get(
            f"config:bidder:{bidder_id}"
        )

        if data is None:
            return None

        return GlobalBidderConfig.model_validate_json(data)

    async def get_bidders(
        self,
        bidder_ids: list[str]
    ) -> dict[str, GlobalBidderConfig]:

        if not bidder_ids:
            return {}

        keys = [
            f"config:bidder:{bidder_id}"
            for bidder_id in bidder_ids
        ]

        values = await self.redis.mget(keys)

        return {
            bidder_id: GlobalBidderConfig.model_validate_json(value)
            for bidder_id, value in zip(bidder_ids, values)
            if value is not None
        }