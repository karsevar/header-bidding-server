from auction_server.repositories.config_repository import ConfigRepository
from auction_server.models.config import ResolvedBidderConfig


class AuctionService:

    def __init__(
        self,
        config_repository: ConfigRepository
    ):
        self.config_repository = config_repository

    async def resolve_bidders(
        self,
        app_id: str,
        placement_id: str
    ) -> list[ResolvedBidderConfig]:

        app = await self.config_repository.get_app(app_id)

        if not app or not app.enabled:
            return []

        placement = app.placements.get(placement_id)

        if not placement or not placement.enabled:
            return []

        eligible_bidder_ids = [
            bidder_id
            for bidder_id, config in placement.bidders.items()
            if config.enabled
            and bidder_id in app.bidders
            and app.bidders[bidder_id].enabled
        ]

        global_configs = (
            await self.config_repository.get_bidders(
                eligible_bidder_ids
            )
        )

        resolved = []

        for bidder_id in eligible_bidder_ids:

            global_config = global_configs.get(bidder_id)

            if not global_config or not global_config.enabled:
                continue

            if placement.format not in global_config.supported_formats:
                continue

            resolved.append(
                ResolvedBidderConfig(
                    bidder_id=bidder_id,
                    endpoint=global_config.endpoint,
                    adapter=global_config.adapter,
                    ortb_version=global_config.ortb_version,
                    timeout_ms=global_config.timeout_ms,
                    app_id=app.bidders[bidder_id].app_id,
                    placement_id=(
                        placement.bidders[bidder_id].placement_id
                    ),
                    bidfloor=placement.bidfloor,
                    currency=placement.currency
                )
            )

        return resolved