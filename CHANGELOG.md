
# Changelog

All notable changes to the **Qamari** theme will be documented in this file.

## [1.1.0] - 2026-12-10

### Added

* **Modular Theme Engine (`src/`):** Clean Python architecture separating color palettes from UI, Semantic, and TextMate builders for scalable future themes and icon packs.
* **Regular & Smart Italic Variants:** Added **Qamari** (strictly upright default) alongside **Qamari Italic** (declaration-only parameter italics plus comments, keywords, and decorators).
* **Studio Quality Validator:** Enforces hex integrity, WCAG contrast against editor background (`>= 5.0:1`), active line highlight (`>= 4.5:1`), and interactive UI surfaces, plus CIEDE2000 perceptual separation (`>= 16.0`) across 33 adjacent token pairs and parameter chroma guards.
* **Multi-Language Coverage:** Unified Semantic and TextMate highlighting for Python, TypeScript/JavaScript, Rust, C/C++, Go, HTML/CSS/SCSS, JSON, YAML, TOML, and Markdown, backed by QA samples.
* **Complete Workbench & Terminal UI:** Added Sticky Scroll styling, hover & autocomplete widgets, secondary buttons, checkboxes, settings UI, context menus, command palette, legible links, descriptions, ghost text, inlay hints, 16-color terminal ANSI palette, Git decorations, and diagnostics.

### Changed

* Calibrated the Midnight palette around 7 disciplined hues with richer coral-salmon parameters (`#faa79e`) to eliminate washout and adjacent color collisions.
* Fixed Python instance attribute highlighting (`self.name` and `@property` unified in emerald sea-mint), builtin decorator precedence (`@property`), string prefixes (`f""`, `r""`), clean unified regex highlighting (green body with pink escapes), upright call-site keyword arguments, and calmer sage docstrings (`#82ab78`), and CSS selector vs property separation.
* Hardened `build_vsix.py` with XML escaping, dynamic theme resolution from `package.json`, and automatic theme generation + validation prior to packaging.
* Cleaned up `README.md` with a dedicated **JetBrainsMono Nerd Font** setup guide and verified palette table.

## [1.0.0] - 2026-12-10

### Added

* Initial release of **Qamari** dark theme for Visual Studio Code.
* Deep midnight-blue workbench and editor UI palette (`#1c2130`, `#171b26`, `#141822`).
* Semantic and TextMate token highlighting with full italic font styling.
* Distinct colors for decorators, parameters, built-in types, custom classes, properties, numeric prefixes (`0x`, `0b`), and language constants.
* Custom vector circular extension icon and standalone Python `.vsix` packager.
