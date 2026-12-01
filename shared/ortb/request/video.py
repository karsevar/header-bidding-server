from typing import Literal, Self

from pydantic import Field, model_validator

from ...base import ORTBBaseModel
from .banner import Banner


class Video(ORTBBaseModel):
    mimes: list[str] = Field(min_length=1)

    minduration: int | None = Field(default=None, ge=0)
    maxduration: int | None = Field(default=None, gt=0)

    protocols: list[int] | None = None

    w: int | None = Field(default=None, gt=0)
    h: int | None = Field(default=None, gt=0)

    startdelay: int | None = None
    placement: int | None = None
    linearity: int | None = None

    skip: Literal[0, 1] | None = None
    skipmin: int = Field(default=0, ge=0)
    skipafter: int = Field(default=0, ge=0)

    minbitrate: int | None = None
    maxbitrate: int | None = None

    pos: int | None = None
    battr: list[int] | None = None
    api: list[int] | None = None

    playbackmethod: list[int] | None = None
    delivery: list[int] | None = None

    companionad: list[Banner] | None = None
    companiontype: list[int] | None = None


    @model_validator(mode="after")
    def validate_duration(self) -> Self:
        if (
            self.minduration is not None
            and self.maxduration is not None
            and self.minduration > self.maxduration
        ):
            raise ValueError(
                "minduration cannot exceed maxduration"
            )

        return self