from pydantic import BaseModel, Field


class DSPConfig(BaseModel):
    name: str
    seat_id: str

    min_cpm: float = Field(ge=0)
    max_cpm: float = Field(ge=0)

    min_latency_ms: int = Field(ge=0)
    max_latency_ms: int = Field(ge=0)

    bid_rate: float = Field(default=0.8, ge=0, le=1)
    error_rate: float = Field(default=0.0, ge=0, le=1)

    supported_formats: list[str] = Field(
        default_factory=lambda: ["banner"]
    )

    currency: str = "USD"


DSP_CONFIGS = {
    "verve": DSPConfig(
        name="DSP A",
        seat_id="verve",
        min_cpm=1.0,
        max_cpm=5.0,
        min_latency_ms=20,
        max_latency_ms=50,
        bid_rate=0.9,
        error_rate=0.01,
        supported_formats=["banner", "video"],
    ),
    "chartboost": DSPConfig(
        name="DSP B",
        seat_id="chartboost",
        min_cpm=3.0,
        max_cpm=10.0,
        min_latency_ms=50,
        max_latency_ms=150,
        bid_rate=0.7,
        error_rate=0.05,
        supported_formats=["banner", "video"],
    ),
    "vungle": DSPConfig(
        name="DSP C",
        seat_id="vungle",
        min_cpm=2.0,
        max_cpm=8.0,
        min_latency_ms=100,
        max_latency_ms=500,
        bid_rate=0.5,
        error_rate=0.1,
        supported_formats=["banner", "video"],
    ),
}
