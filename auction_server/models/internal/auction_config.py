from pydantic import BaseModel, Field


class AuctionConfig(BaseModel):
    default_timeout_ms: int = Field(
        default=150,
        gt=0,
    )

    max_timeout_ms: int = Field(
        default=250,
        gt= 0,
    )

    response_buffer_ms: int = Field(
        default=10,
        ge=0,
    )

    currency: str = "USD"