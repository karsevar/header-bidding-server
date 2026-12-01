from pydantic import Field

from ...base import ORTBBaseModel


class Format(ORTBBaseModel):
    w: int | None = Field(default=None, gt=0)
    h: int | None = Field(default=None, gt=0)

    wratio: int | None = Field(default=None, gt=0)
    hratio: int | None = Field(default=None, gt=0)
    wmin: int | None = Field(default=None, gt=0)


class Banner(ORTBBaseModel):
    id: str | None = None

    w: int | None = Field(default=None, gt=0)
    h: int | None = Field(default=None, gt=0)

    format: list[Format] | None = None

    pos: int | None = None
    btype: list[int] | None = None
    battr: list[int] | None = None

    mimes: list[str] | None = None
    topframe: int | None = None
    expdir: list[int] | None = None
    api: list[int] | None = None