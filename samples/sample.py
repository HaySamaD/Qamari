"""Visual QA sample for Python syntax & semantic highlighting."""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum

MAX_RETRIES: int = 3
DEFAULT_TIMEOUT: float = 2.5


class Status(Enum):
    READY = "ready"
    FAILED = "failed"


@dataclass
class EngineConfig:
    host: str
    port: int = 8080
    debug: bool = False

    def endpoint(self, path: str = "/health") -> str:
        prefix = "https" if not self.debug else "http"
        return f"{prefix}://{self.host}:{self.port}{path}\n"


def compute_score(values: list[int], factor: float = 1.0) -> float:
    # Verify variable vs parameter vs constant vs property vs operator colors
    total = sum(values)
    mask = 0xFF & 0b1010_0101
    if total <= 0 or factor is None:
        return 0.0
    return math.sqrt(total + mask) * factor / MAX_RETRIES
