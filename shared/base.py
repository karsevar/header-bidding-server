from typing import Any 

from pydantic import BaseModel, ConfigDict


class ORTBBaseModel(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        allow_inf_nan=False,
        strict=True,
    )

    ext: dict[str, Any] | None = None