"""Qamari Midnight palette: studio-calibrated 7-hue lunar canvas verified by WCAG & CIEDE2000."""

from __future__ import annotations

from src.palettes.schema import ThemePalette

MIDNIGHT_PALETTE = ThemePalette(
    id_prefix="qamari",
    display_name="Qamari",
    file_prefix="qamari",
    theme_type="dark",
    ui_theme="vs-dark",

    # Surfaces
    editor_bg="#1c2130",
    sidebar_bg="#171b26",
    chrome_bg="#131722",
    line_highlight="#242b3e",
    selection_bg="#323d59",
    inactive_selection_bg="#283045",
    hover_bg="#22293d",
    active_list_bg="#2b3652",
    border="#283047",
    border_strong="#36415e",
    indent_guide="#282f42",
    indent_guide_active="#475475",

    # UI Foreground
    fg="#e2e8f2",
    fg_muted="#c6d1e3",
    fg_subtle="#6b7894",
    line_number="#566078",
    line_number_active="#c6d1e3",
    accent="#5ea8ff",

    # Syntax Tokens (Locked studio palette)
    comment="#74829e",          # Cool slate (4.15:1)
    keyword="#c98eff",          # Lunar violet: control flow, storage, logical keywords
    function="#5ea8ff",         # Lunar sapphire blue: functions & methods
    class_type="#f0d26e",       # Warm champagne gold: classes, structs, interfaces, CSS classes
    builtin_type="#58d5ed",     # Crisp ice cyan: primitive types, string prefixes, CSS values
    string="#a9db70",           # Botanical olive-lime: runtime strings
    docstring="#82ab78",        # Calm muted sage: docstrings & API doc blocks (6.14:1)
    escape="#f07ec8",           # Vivid orchid pink: escapes
    number="#f59856",           # Warm copper-orange: numeric literals & bases
    constant="#f59856",         # Warm copper-orange: USER_CONSTANTS, enum members, __name__
    builtin_constant="#f26176", # Vivid coral-crimson: True, False, None, null, HTML/CSS tags
    decorator="#f07ec8",        # Orchid pink: decorators, macros, CSS pseudo-selectors
    parameter="#faa79e",        # Warm coral-salmon: parameters
    self_param="#92a9c8",       # Calm lunar steel-blue: self, cls, this, super
    property="#4cd4a3",         # Fresh emerald sea-mint: properties, attributes, config keys
    namespace="#bccbe2",        # Cool lunar silver: modules, namespaces, packages
    operator="#7db4e0",         # Calm steel-sky: operators
    punctuation="#8594b0",      # Calm slate: braces, colons, delimiters

    # Diagnostics & Git
    error="#f26176",
    warning="#f0d26e",
    info="#5ea8ff",
    git_added="#a9db70",
    git_modified="#5ea8ff",
    git_deleted="#f26176",
    git_untracked="#4cd4a3",
    git_ignored="#626d85",
    git_conflict="#f59856",

    # Terminal ANSI (16 colors)
    ansi_black="#2a3247",
    ansi_red="#f26176",
    ansi_green="#a9db70",
    ansi_yellow="#f0d26e",
    ansi_blue="#5ea8ff",
    ansi_magenta="#c98eff",
    ansi_cyan="#4cd4a3",
    ansi_white="#c6d1e3",
    ansi_bright_black="#6b7894",
    ansi_bright_red="#f48b9c",
    ansi_bright_green="#b7e386",
    ansi_bright_yellow="#f7dc86",
    ansi_bright_blue="#58d5ed",
    ansi_bright_magenta="#f07ec8",
    ansi_bright_cyan="#6ce5d0",
    ansi_bright_white="#e2e8f2",
)
