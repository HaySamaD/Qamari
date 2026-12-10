"""Automated validation for hex syntax, WCAG contrast, CIEDE2000 separation, chroma, and UI legibility."""

from __future__ import annotations

import math
import re
from dataclasses import fields

from src.palettes.schema import ThemePalette

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}([0-9a-fA-F]{2})?$")

ACTIVE_SYNTAX_FIELDS = (
    "fg",
    "keyword",
    "function",
    "class_type",
    "builtin_type",
    "string",
    "docstring",
    "escape",
    "number",
    "builtin_constant",
    "constant",
    "decorator",
    "parameter",
    "self_param",
    "property",
    "namespace",
    "operator",
    "punctuation",
)

ADJACENT_DISTINCT_PAIRS: tuple[tuple[str, str], ...] = (
    ("keyword", "constant"),
    ("keyword", "namespace"),
    ("keyword", "function"),
    ("keyword", "class_type"),
    ("keyword", "builtin_constant"),
    ("keyword", "self_param"),
    ("parameter", "number"),
    ("parameter", "constant"),
    ("parameter", "class_type"),
    ("parameter", "builtin_type"),
    ("parameter", "builtin_constant"),
    ("parameter", "self_param"),
    ("parameter", "string"),
    ("parameter", "property"),
    ("parameter", "fg"),
    ("parameter", "decorator"),
    ("self_param", "property"),
    ("self_param", "builtin_constant"),
    ("self_param", "fg"),
    ("fg", "property"),
    ("fg", "constant"),
    ("string", "number"),
    ("string", "escape"),
    ("string", "property"),
    ("function", "builtin_type"),
    ("function", "property"),
    ("function", "class_type"),
    ("function", "constant"),
    ("class_type", "constant"),
    ("class_type", "builtin_type"),
    ("constant", "builtin_constant"),
    ("constant", "builtin_type"),
    ("property", "builtin_type"),
)


def _srgb_channel_to_linear(hex_byte: str) -> float:
    c = int(hex_byte, 16) / 255.0
    if c <= 0.03928:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r = _srgb_channel_to_linear(h[0:2])
    g = _srgb_channel_to_linear(h[2:4])
    b = _srgb_channel_to_linear(h[4:6])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = relative_luminance(hex1)
    l2 = relative_luminance(hex2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def _hex_to_lab(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    r = _srgb_channel_to_linear(h[0:2])
    g = _srgb_channel_to_linear(h[2:4])
    b = _srgb_channel_to_linear(h[4:6])
    x = (r * 0.4124564 + g * 0.3575761 + b * 0.1804375) / 0.95047
    y = (r * 0.2126729 + g * 0.7151522 + b * 0.0721750) / 1.00000
    z = (r * 0.0193339 + g * 0.1191920 + b * 0.9503041) / 1.08883

    def _f(t: float) -> float:
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0

    fx, fy, fz = _f(x), _f(y), _f(z)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def delta_e_2000(hex1: str, hex2: str) -> float:
    """Compute perceptual CIEDE2000 color difference between two sRGB hex colors."""
    l1, a1, b1 = _hex_to_lab(hex1)
    l2, a2, b2 = _hex_to_lab(hex2)
    avg_l = (l1 + l2) / 2.0
    c1, c2 = math.hypot(a1, b1), math.hypot(a2, b2)
    avg_c = (c1 + c2) / 2.0
    g = 0.5 * (1.0 - math.sqrt((avg_c**7) / (avg_c**7 + 25.0**7)))
    a1p, a2p = a1 * (1.0 + g), a2 * (1.0 + g)
    c1p, c2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    avg_cp = (c1p + c2p) / 2.0
    h1p = math.degrees(math.atan2(b1, a1p)) % 360.0 if c1p > 1e-6 else 0.0
    h2p = math.degrees(math.atan2(b2, a2p)) % 360.0 if c2p > 1e-6 else 0.0

    if c1p * c2p == 0.0:
        dhp, avg_hp = 0.0, h1p + h2p
    else:
        diff = h2p - h1p
        if abs(diff) <= 180.0:
            dhp = diff
        elif diff > 180.0:
            dhp = diff - 360.0
        else:
            dhp = diff + 360.0
        if abs(h1p - h2p) <= 180.0:
            avg_hp = (h1p + h2p) / 2.0
        elif (h1p + h2p) < 360.0:
            avg_hp = (h1p + h2p + 360.0) / 2.0
        else:
            avg_hp = (h1p + h2p - 360.0) / 2.0

    dlp = l2 - l1
    dcp = c2p - c1p
    dhp_term = 2.0 * math.sqrt(c1p * c2p) * math.sin(math.radians(dhp / 2.0))
    t = (
        1.0
        - 0.17 * math.cos(math.radians(avg_hp - 30.0))
        + 0.24 * math.cos(math.radians(2.0 * avg_hp))
        + 0.32 * math.cos(math.radians(3.0 * avg_hp + 6.0))
        - 0.20 * math.cos(math.radians(4.0 * avg_hp - 63.0))
    )
    d_theta = 30.0 * math.exp(-(((avg_hp - 275.0) / 25.0) ** 2))
    rc = 2.0 * math.sqrt((avg_cp**7) / (avg_cp**7 + 25.0**7))
    sl = 1.0 + (0.015 * ((avg_l - 50.0) ** 2)) / math.sqrt(20.0 + (avg_l - 50.0) ** 2)
    sc = 1.0 + 0.045 * avg_cp
    sh = 1.0 + 0.015 * avg_cp * t
    rt = -math.sin(math.radians(2.0 * d_theta)) * rc
    return math.sqrt(
        (dlp / sl) ** 2
        + (dcp / sc) ** 2
        + (dhp_term / sh) ** 2
        + rt * (dcp / sc) * (dhp_term / sh)
    )


def validate_palette(p: ThemePalette) -> None:
    non_color_fields = {"id_prefix", "display_name", "file_prefix", "theme_type", "ui_theme"}
    errors: list[str] = []

    for f in fields(p):
        if f.name in non_color_fields:
            continue
        val = getattr(p, f.name)
        if not isinstance(val, str) or not HEX_RE.match(val):
            errors.append(f"[{p.display_name}] Invalid hex color for '{f.name}': {val!r}")

    if errors:
        raise ValueError("\n".join(errors))

    # 1. WCAG contrast checks against editor_bg AND active line_highlight
    min_bg = float("inf")
    min_lh = float("inf")
    for name in ACTIVE_SYNTAX_FIELDS:
        color = getattr(p, name)
        c_bg = contrast_ratio(color, p.editor_bg)
        c_lh = contrast_ratio(color, p.line_highlight)
        min_bg = min(min_bg, c_bg)
        min_lh = min(min_lh, c_lh)
        if c_bg < 5.0:
            errors.append(
                f"[{p.display_name}] Low editor_bg contrast for '{name}' ({color}): {c_bg:.2f}:1 (required >= 5.00:1)"
            )
        if c_lh < 4.5:
            errors.append(
                f"[{p.display_name}] Low line_highlight contrast for '{name}' ({color}): {c_lh:.2f}:1 (required >= 4.50:1)"
            )

    comment_ratio = contrast_ratio(p.comment, p.editor_bg)
    if comment_ratio < 3.8:
        errors.append(
            f"[{p.display_name}] Low contrast for 'comment' ({p.comment}): {comment_ratio:.2f}:1 (required >= 3.80:1)"
        )

    # 2. Perceptual CIEDE2000 separation check across 33 adjacent token pairs
    min_de = float("inf")
    closest_pair = ("", "")
    for a, b in ADJACENT_DISTINCT_PAIRS:
        ca, cb = getattr(p, a), getattr(p, b)
        de = delta_e_2000(ca, cb)
        if de < min_de:
            min_de = de
            closest_pair = (a, b)
        if de < 16.0:
            errors.append(
                f"[{p.display_name}] Perceptual collision between '{a}' ({ca}) and '{b}' ({cb}): "
                f"CIEDE2000={de:.2f} (required >= 16.00)"
            )

    # 3. Anti-washout guard on parameters (ensures distinct presence against white variables)
    param_fg_de = delta_e_2000(p.parameter, p.fg)
    _, pa, pb = _hex_to_lab(p.parameter)
    param_chroma = math.hypot(pa, pb)
    if param_fg_de < 26.0 or param_chroma < 32.0:
        errors.append(
            f"[{p.display_name}] Parameter color ({p.parameter}) too pale/close to fg: "
            f"dE_fg={param_fg_de:.2f} (req >= 26.0), C*={param_chroma:.2f} (req >= 32.0)"
        )

    if errors:
        raise ValueError("\n".join(errors))

    print(
        f"[OK] Palette '{p.display_name}' passed studio QA "
        f"(bg>= {min_bg:.2f}:1 | line>= {min_lh:.2f}:1 | comment= {comment_ratio:.2f}:1 | "
        f"min pair dE2000= {min_de:.2f} [{closest_pair[0]} vs {closest_pair[1]}] | "
        f"param dE_fg= {param_fg_de:.2f}, C*= {param_chroma:.1f})"
    )


def validate_theme_document(doc: dict[str, object]) -> None:
    required_keys = ("name", "type", "semanticHighlighting", "colors", "semanticTokenColors", "tokenColors")
    for key in required_keys:
        if key not in doc:
            raise ValueError(f"Generated theme missing required key: {key}")

    colors = doc["colors"]
    if not isinstance(colors, dict):
        raise ValueError("Theme 'colors' must be a dict.")
    for k, v in colors.items():
        if not isinstance(v, str) or not HEX_RE.match(v):
            raise ValueError(f"Invalid UI color '{k}': {v!r}")

    # Verify key interactive UI contrast requirements
    ui_contrast_checks = (
        ("textLink.foreground", "terminal.background", 7.0),
        ("descriptionForeground", "terminal.background", 6.5),
        ("editorGhostText.foreground", "editor.background", 4.5),
        ("editor.foreground", "editorStickyScroll.background", 10.0),
        ("editorHoverWidget.foreground", "editorHoverWidget.background", 10.0),
        ("editorSuggestWidget.foreground", "editorSuggestWidget.background", 10.0),
        ("button.secondaryForeground", "button.secondaryBackground", 7.0),
        ("textPreformat.foreground", "textCodeBlock.background", 9.0),
    )
    for fg_key, bg_key, min_ratio in ui_contrast_checks:
        if fg_key not in colors or bg_key not in colors:
            raise ValueError(f"Missing required UI key pair: {fg_key}, {bg_key}")
        ratio = contrast_ratio(colors[fg_key][:7], colors[bg_key][:7])
        if ratio < min_ratio:
            raise ValueError(
                f"Low UI contrast for '{fg_key}' on '{bg_key}': {ratio:.2f}:1 (required >= {min_ratio:.2f}:1)"
            )
