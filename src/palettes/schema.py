"""Strict palette schema so every future Qamari theme shares the same contract."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ThemePalette:
    # Identity
    id_prefix: str
    display_name: str
    file_prefix: str
    theme_type: str  # "dark" or "light"
    ui_theme: str    # "vs-dark" or "vs"

    # Surfaces
    editor_bg: str
    sidebar_bg: str
    chrome_bg: str
    line_highlight: str
    selection_bg: str
    inactive_selection_bg: str
    hover_bg: str
    active_list_bg: str
    border: str
    border_strong: str
    indent_guide: str
    indent_guide_active: str

    # UI Foreground
    fg: str
    fg_muted: str
    fg_subtle: str
    line_number: str
    line_number_active: str
    accent: str

    # Syntax Tokens
    comment: str
    keyword: str
    function: str
    class_type: str
    builtin_type: str
    string: str
    docstring: str
    escape: str
    number: str
    builtin_constant: str
    constant: str
    decorator: str
    parameter: str
    self_param: str
    property: str
    namespace: str
    operator: str
    punctuation: str

    # Diagnostics & Git
    error: str
    warning: str
    info: str
    git_added: str
    git_modified: str
    git_deleted: str
    git_untracked: str
    git_ignored: str
    git_conflict: str

    # Terminal ANSI (16 colors)
    ansi_black: str
    ansi_red: str
    ansi_green: str
    ansi_yellow: str
    ansi_blue: str
    ansi_magenta: str
    ansi_cyan: str
    ansi_white: str
    ansi_bright_black: str
    ansi_bright_red: str
    ansi_bright_green: str
    ansi_bright_yellow: str
    ansi_bright_blue: str
    ansi_bright_magenta: str
    ansi_bright_cyan: str
    ansi_bright_white: str
