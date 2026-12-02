from .base import BaseBidderAdapter 
from .openrtb import OpenRTBAdapter
from .chartboost import ChartboostAdapter

from auction_server.models.internal.bidder_config import BidderConfig


class BidderRegistry:

    ADAPTER_TYPES: dict[
        str, type[BaseBidderAdapter]
    ] = {
        "openrtb": OpenRTBAdapter,
        "chartboost": ChartboostAdapter,
    }

    def __init__(
        self,
        configs: list[BidderConfig],
    ):
        self._adapters: dict[
            str, BaseBidderAdapter
        ] = {}

        for config in configs:
            self.register(config)


    @classmethod
    def create_adapter(cls, config: BidderConfig) -> BaseBidderAdapter:
        return cls.ADAPTER_TYPES[config.adapter](config)

    def register(self, config: BidderConfig) -> None:
        self._adapters[config.id] = self.create_adapter(config)

    def get(
        self,
        bidder_id: str,
    ) -> BaseBidderAdapter:

        return self._adapters[bidder_id]

    def get_enabled(
        self,
    ) -> list[BaseBidderAdapter]:

        return [
            adapter
            for adapter in self._adapters.values()
            if adapter.config.enabled
        ]