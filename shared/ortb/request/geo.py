from pydantic import Field

from ...base import ORTBBaseModel


class Geo(ORTBBaseModel):
    lat: float | None = Field(
        default=None, ge=-90, le=90
    )

    lon: float | None = Field(
        default=None, ge=-180, le=180
    )

    type: int | None = None
    accuracy: int | None = None
    lastfix: int | None = None
    ipservice: int | None = None

    country: str | None = None
    region: str | None = None
    regionfips104: str | None = None

    metro: str | None = None
    city: str | None = None
    zip: str | None = None

    utcoffset: int | None = None