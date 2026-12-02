from typing import Literal

from pydantic import BaseModel, Field


AdFormat = Literal[
    "banner",
    "interstitial",
    "rewarded"
]


class GlobalBidderConfig(BaseModel):
    bidder_id: str
    name: str
    enabled: bool = True
    endpoint: str
    timeout_ms: int = Field(gt=0)
    adapter: Literal["openrtb", "chartboost"] = "openrtb"
    ortb_version: str = "2.5"
    supported_formats: list[AdFormat]


class AppBidderConfig(BaseModel):
    enabled: bool = True
    app_id: str


class PlacementBidderConfig(BaseModel):
    enabled: bool = True
    placement_id: str


class PlacementConfig(BaseModel):
    placement_id: str
    name: str
    enabled: bool = True
    format: AdFormat
    bidfloor: float = Field(ge=0)
    currency: str = "USD"

    width: int | None = None
    height: int | None = None

    bidders: dict[str, PlacementBidderConfig] = Field(
        default_factory=dict
    )


class AppConfig(BaseModel):
    app_id: str
    name: str
    bundle: str
    publisher_id: str
    platform: Literal["ios", "android"]
    enabled: bool = True

    bidders: dict[str, AppBidderConfig] = Field(
        default_factory=dict
    )

    placements: dict[str, PlacementConfig] = Field(
        default_factory=dict
    )


class ResolvedBidderConfig(BaseModel):
    bidder_id: str
    adapter: Literal["openrtb", "chartboost"] = "openrtb"
    ortb_version: str = "2.5"
    endpoint: str
    timeout_ms: int
    app_id: str
    placement_id: str
    bidfloor: float
    currency: str