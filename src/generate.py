"""Generate all Qamari VS Code theme JSON files from registered palettes."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.engine.semantic import build_semantic_tokens
from src.engine.textmate import build_token_colors
from src.engine.ui import build_ui_colors
from src.engine.validator import validate_palette, validate_theme_document
from src.palettes import PALETTES, ThemePalette

THEMES_DIR = ROOT / "themes"


def build_theme_document(p: ThemePalette, italic: bool) -> dict[str, object]:
    name = f"{p.display_name} Italic" if italic else p.display_name
    return {
        "name": name,
        "type": p.theme_type,
        "semanticHighlighting": True,
        "colors": build_ui_colors(p),
        "semanticTokenColors": build_semantic_tokens(p, italic=italic),
        "tokenColors": build_token_colors(p, italic=italic),
    }


def generate_all() -> list[Path]:
    THEMES_DIR.mkdir(parents=True, exist_ok=True)
    generated_files: list[Path] = []

    for palette in PALETTES:
        validate_palette(palette)

        variants = [
            (False, f"{palette.file_prefix}-theme.json"),
            (True, f"{palette.file_prefix}-italic-theme.json"),
        ]

        for italic, filename in variants:
            doc = build_theme_document(palette, italic=italic)
            validate_theme_document(doc)

            out_path = THEMES_DIR / filename
            out_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
            generated_files.append(out_path)
            print(f"[GEN] {out_path.relative_to(ROOT)} ({doc['name']})")

    return generated_files


if __name__ == "__main__":
    generate_all()
