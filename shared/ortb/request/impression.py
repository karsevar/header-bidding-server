from typing import Literal, Self

from pydantic import Field, model_validator

from ...base import ORTBBaseModel
from .banner import Banner
from .video import Video


class Impression(ORTBBaseModel):
    id: str = Field(min_length=1)

    banner: Banner | None = None
    video: Video | None = None

    displaymanager: str | None = None
    displaymanagerver: str | None = None

    instl: Literal[0, 1] = 0
    tagid: str | None = None

    bidfloor: float = Field(default=0.0, ge=0)
    bidfloorcur: str = "USD"

    secure: Literal[0, 1] | None = None
    exp: int | None = Field(default=None, gt=0)


    @model_validator(mode="after")
    def validate_media_type(self) -> Self:
        if self.banner is None and self.video is None:
            raise ValueError(
                "Impression must contain banner or video"
            )

        return self