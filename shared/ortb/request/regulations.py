from typing import Literal

from ...base import ORTBBaseModel


class Regs(ORTBBaseModel):
    coppa: Literal[0, 1] | None = None