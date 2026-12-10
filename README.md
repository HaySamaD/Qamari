<div align="center">
  <img src="assets/icon.png" alt="Qamari Logo" width="128" height="128" />
  <h1>Qamari</h1>
  <p><strong>A deep midnight-blue dark theme for Visual Studio Code with vivid semantic syntax highlighting and full italic styling.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-5ea8ff?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/VS%20Code-%5E1.80.0-be84fc?style=flat-square" alt="VS Code Version" />
    <img src="https://img.shields.io/badge/license-MIT-a8d96e?style=flat-square" alt="License" />
  </p>
</div>

---

## Preview

![Qamari Preview](assets/preview.png)

> Shown with **JetBrainsMono Nerd Font**, font ligatures enabled, and Python semantic highlighting.

---

## Features

- **Deep Midnight-Blue Canvas:** Easy on the eyes during long coding sessions without harsh pure-black contrast (`#1c2130` editor, `#171b26` sidebar, `#141822` chrome).
- **Semantic-First Highlighting:** Clean visual hierarchy separating keywords, decorators, classes, built-in types, parameters, properties, functions, and constants.
- **Full Italic Typography:** Designed to pair smoothly with cursive/italic monospace fonts like JetBrains Mono or Victor Mono.
- **Distraction-Free UI:** Subtle borders, calm line numbers, and balanced selection/highlight states across editor, tabs, sidebar, and integrated terminal.

---

## Color Palette

| Role | Color | Hex |
| :--- | :---: | :--- |
| Editor Background | ![#1c2130](https://placehold.co/15x15/1c2130/1c2130.png) | `#1c2130` |
| Sidebar Background | ![#171b26](https://placehold.co/15x15/171b26/171b26.png) | `#171b26` |
| Activity / Title Bar | ![#141822](https://placehold.co/15x15/141822/141822.png) | `#141822` |
| Foreground / Variables | ![#e2e8f0](https://placehold.co/15x15/e2e8f0/e2e8f0.png) | `#e2e8f0` |
| Keywords | ![#be84fc](https://placehold.co/15x15/be84fc/be84fc.png) | `#be84fc` |
| Functions & Methods | ![#5ea8ff](https://placehold.co/15x15/5ea8ff/5ea8ff.png) | `#5ea8ff` |
| Classes & Custom Types | ![#f0b865](https://placehold.co/15x15/f0b865/f0b865.png) | `#f0b865` |
| Built-in Types | ![#7dd3fc](https://placehold.co/15x15/7dd3fc/7dd3fc.png) | `#7dd3fc` |
| Strings & Docstrings | ![#a8d96e](https://placehold.co/15x15/a8d96e/a8d96e.png) | `#a8d96e` |
| Numbers | ![#95d1a0](https://placehold.co/15x15/95d1a0/95d1a0.png) | `#95d1a0` |
| Booleans & Constants | ![#f25f6c](https://placehold.co/15x15/f25f6c/f25f6c.png) | `#f25f6c` |
| Decorators | ![#f472b6](https://placehold.co/15x15/f472b6/f472b6.png) | `#f472b6` |
| Parameters | ![#ffab70](https://placehold.co/15x15/ffab70/ffab70.png) | `#ffab70` |
| Properties & Attributes | ![#5ecbc1](https://placehold.co/15x15/5ecbc1/5ecbc1.png) | `#5ecbc1` |
| Comments | ![#5c6370](https://placehold.co/15x15/5c6370/5c6370.png) | `#5c6370` |

---

## Installation

### Option 1: Install from `.vsix` Release
1. Download the latest `qamari-theme-x.y.z.vsix` file from the [Releases](https://github.com/HaySamaD/Qamari/releases) page.
2. Install it via terminal:
   ```bash
   code --install-extension qamari-theme-1.0.0.vsix
   ```
   Or in VS Code: open **Extensions** (`Ctrl+Shift+X`) -> click the **`...`** menu -> **Install from VSIX...**.

### Option 2: Build from Source (Python 3, no Node.js required)
```bash
git clone https://github.com/HaySamaD/Qamari.git
cd Qamari
python build_vsix.py
code --install-extension qamari-theme-1.0.0.vsix --force
```

Then activate the theme via `Ctrl+K Ctrl+T` -> select **Qamari**.

---

## Recommended Settings

For the exact look shown in the preview:

```json
{
    "workbench.colorTheme": "Qamari",
    "editor.fontFamily": "'JetBrainsMono Nerd Font', Consolas, 'Courier New', monospace",
    "editor.fontLigatures": true,
    "editor.semanticHighlighting.enabled": "configuredByTheme",
    "editor.bracketPairColorization.enabled": false
}
```

---

## Manual Installation (GitHub Releases)

Download the latest `.vsix` package directly from [GitHub Releases](https://github.com/HaySamaD/Qamari/releases/latest) and install it in VS Code:

1. Download `qamari-theme-*.vsix` from the latest release assets.
2. Install via terminal:
   ```bash
   code --install-extension qamari-theme-*.vsix
   ```
   Or in VS Code: open **Extensions** (`Ctrl+Shift+X`) → click **`...`** → **Install from VSIX...**

## License

Released under the [MIT License](LICENSE).
