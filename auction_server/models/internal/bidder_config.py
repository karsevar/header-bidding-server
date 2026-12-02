from typing import Any 

from pydantic import BaseModel, Field


class BidderConfig(BaseModel):
    id: str
    name: str
    adapter: str
    endpoint: str
    ortb_version: str = "2.5"

    enabled: bool = True 

    timeout_ms: int = Field(
        default=100,
        gt=0
    )

    supported_formats: list[str] = Field(
        default_factory=lambda: ["banner"]
    )

    params: dict[str, Any] = Field(
        default_factory=dict
    )