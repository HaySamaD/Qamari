# Changelog

All notable changes to the **Qamari** theme will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.4] - 2026-12-11

### Fixed
- Added `<GalleryFlags>Public</GalleryFlags>` to `extension.vsixmanifest` in `build_vsix.py` so the extension publishes publicly on the VS Code Marketplace.

## [1.1.3] - 2026-12-11

### Fixed
- Repaired malformed XML namespace and manifest URLs in `build_vsix.py` and `package.json` that caused Marketplace upload error `TF400898`.
- Added automated XML well-formedness and corrupted-URL validation inside `build_vsix.py` before packaging.

## [1.1.1] - 2026-12-10

### Added
- Continuous Integration workflow (`.github/workflows/ci.yml`) running palette validation, generated-theme drift checks, and VSIX build verification on every push and pull request.
- `CONTRIBUTING.md` documenting the modular palette architecture, automated quality checks, and release workflow.
- Structured GitHub issue templates (`.github/ISSUE_TEMPLATE/`) for syntax/UI bug reports and feature/theme requests.
- Automated `README.md` and `LICENSE` integrity checks plus GitHub blob link rewriting in `build_vsix.py` for clean VS Code Marketplace rendering.
- Tag-to-manifest version verification in `.github/workflows/release.yml`.

### Changed
- Expanded `package.json` Marketplace keywords for multi-language discovery (`javascript`, `c`, `cpp`, `css`, `yaml`, `markdown`, `vscode-theme`) and added `qna` issue routing.
- Excluded `CONTRIBUTING.md` from packaged `.vsix` archives via `.vscodeignore`.

### Fixed
- Fixed broken Markdown link syntax inside the `git clone` code block, indented code fence formatting, and the `LICENSE` link in `README.md`.
- Fixed minor wording typo in the `1.1.0` changelog entry.

## [1.1.0] - 2026-12-10

### Added
- **Modular Theme Engine (`src/`):** Clean Python architecture separating color palettes from UI, Semantic, and TextMate builders for scalable future themes and icon packs.
- **Regular & Smart Italic Variants:** Added **Qamari** (strictly upright default) alongside **Qamari Italic** (declaration-only parameter italics plus comments, keywords, and decorators).
- **Studio Quality Validator:** Enforces hex integrity, WCAG contrast against editor background (`>= 5.0:1`), active line highlight (`>= 4.5:1`), and interactive UI surfaces, plus CIEDE2000 perceptual separation (`>= 16.0`) across 33 adjacent token pairs and parameter chroma guards.
- **Multi-Language Coverage:** Unified Semantic and TextMate highlighting for Python, TypeScript/JavaScript, Rust, C/C++, Go, HTML/CSS/SCSS, JSON, YAML, TOML, and Markdown, backed by QA samples.
- **Complete Workbench & Terminal UI:** Added Sticky Scroll styling, hover & autocomplete widgets, secondary buttons, checkboxes, settings UI, context menus, command palette, legible links, descriptions, ghost text, inlay hints, 16-color terminal ANSI palette, Git decorations, and diagnostics.

### Changed
- Calibrated the Midnight palette around 7 disciplined hues with richer coral-salmon parameters (`#faa79e`) to eliminate washout and adjacent color collisions.
- Fixed Python instance attribute highlighting (`self.name` and `@property` unified in emerald sea-mint), builtin decorator precedence (`@property`), string prefixes (`f""`, `r""`), clean unified regex highlighting (green body with pink escapes), upright call-site keyword arguments, calmer sage docstrings (`#82ab78`), and CSS selector vs property separation.
- Hardened `build_vsix.py` with XML escaping, dynamic theme resolution from `package.json`, and automatic theme generation + validation prior to packaging.
- Cleaned up `README.md` with a dedicated **JetBrainsMono Nerd Font** setup guide and verified palette table.

## [1.0.0] - 2026-12-10

### Added
- Initial release of **Qamari** dark theme for Visual Studio Code.
- Deep midnight-blue workbench and editor UI palette (`#1c2130`, `#171b26`, `#141822`).
- Semantic and TextMate token highlighting with full italic font styling.
- Distinct colors for decorators, parameters, built-in types, custom classes, properties, numeric prefixes (`0x`, `0b`), and language constants.
- Custom vector circular extension icon and standalone Python `.vsix` packager.

[1.1.4]: https://github.com/HaySamaD/Qamari/compare/v1.1.3...v1.1.4
[1.1.3]: https://github.com/HaySamaD/Qamari/compare/v1.1.1...v1.1.3
[1.1.1]: https://github.com/HaySamaD/Qamari/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/HaySamaD/Qamari/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/HaySamaD/Qamari/releases/tag/v1.0.0
