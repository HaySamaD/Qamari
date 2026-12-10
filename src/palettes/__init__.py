"""Registry of all Qamari color palettes."""

from __future__ import annotations

from src.palettes.midnight import MIDNIGHT_PALETTE
from src.palettes.schema import ThemePalette

# Add new palettes here in future releases to auto-generate Regular & Italic variants.
PALETTES: list[ThemePalette] = [
    MIDNIGHT_PALETTE,
]

__all__ = ["ThemePalette", "PALETTES", "MIDNIGHT_PALETTE"]
