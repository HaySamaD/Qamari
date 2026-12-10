# Contributing to Qamari

Thank you for your interest in improving **Qamari**. This repository treats color themes as engineered software: theme JSON files are generated deterministically from typed Python palettes and validated automatically before packaging.

---

## Architecture

```text
src/
├── palettes/
│   ├── schema.py      # Strict dataclass contract for all Qamari palettes
│   ├── midnight.py    # Core Midnight palette
│   └── __init__.py    # Palette registry (add new palettes here)
├── engine/
│   ├── ui.py          # Workbench, editor, sticky scroll, popups, git, terminal ANSI
│   ├── semantic.py    # Language-agnostic semantic token rules
│   ├── textmate.py    # Multi-language TextMate grammar rules
│   └── validator.py   # Hex, WCAG contrast, CIEDE2000 pair separation & UI checks
└── generate.py        # Outputs Regular and Italic JSON files to themes/
```

### Golden Rule
**Never edit files inside `themes/` directly.** Always modify the source files under `src/` and regenerate via Python. CI will reject any pull request where `themes/` drifts from `src/`.

---

## Local Development Workflow

Requires Python 3.10+ (standard library only, no Node.js required):

```bash
# 1. Regenerate and validate all themes
python3 src/generate.py

# 2. Validate README.md, LICENSE, and package the .vsix extension
python3 build_vsix.py

# 3. Install locally in VS Code for visual QA
code --install-extension qamari-theme-*.vsix --force
```

Then run `Developer: Reload Window` in VS Code and inspect both **Qamari** and **Qamari Italic** against the files in `samples/`.

---

## Automated Quality Gates

Every palette must pass `src/engine/validator.py`:
- **Active Syntax Contrast:** `>= 5.0:1` against `editor_bg` and `>= 4.5:1` against `line_highlight`.
- **Comment Legibility:** `>= 3.8:1` against `editor_bg`.
- **Perceptual Separation:** `CIEDE2000 >= 16.0` across 33 adjacent token pairs, plus parameter chroma guards against washout.
- **Interactive UI Contrast:** Verified minimums on links, descriptions, ghost text, sticky scroll, hover/suggest popups, code blocks, and secondary buttons.

---

## Commit & Pull Request Guidelines

- Branch off `main` using descriptive names (`feat/...`, `fix/...`, `docs/...`).
- Follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `refactor:`, `ci:`, `chore:`).
- For visual or syntax fixes, include before/after screenshots and the TextMate/semantic scope from `Developer: Inspect Editor Tokens and Scopes`.
