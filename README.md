<div align="center">
  <img src="assets/icon.png" alt="Qamari Logo" width="128" height="128" />
  <h1>Qamari</h1>
  <p><strong>A deep midnight-blue dark theme for Visual Studio Code with studio-calibrated multi-language semantic highlighting, available in Regular and Smart Italic variants.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/version-1.1.4-5ea8ff?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/VS%20Code-%5E1.80.0-c98eff?style=flat-square" alt="VS Code Version" />
    <img src="https://img.shields.io/badge/license-MIT-a9db70?style=flat-square" alt="License" />
  </p>
</div>

---

## Preview

![Qamari Preview](assets/preview.png)

> Shown with **JetBrainsMono Nerd Font**, font ligatures enabled, and semantic highlighting.

---

## Variants

- **Qamari** *(Default)* — Clean, strictly upright typography across all tokens for maximum long-session legibility.
- **Qamari Italic** — Smart selective italics applied to comments, keywords, decorators, and parameter declarations while keeping expressions, identifiers, strings, regexes, and types crisp and upright.

---

## Features

- **Deep Midnight-Blue Canvas:** Balanced dark surfaces (`#1c2130` editor, `#171b26` sidebar & terminal, `#131722` chrome) without harsh pure-black glare.
- **Mathematically Verified Palette:** Every active token passes strict WCAG contrast checks against both editor background (`>= 5.0:1`) and active line highlight (`>= 4.5:1`), plus CIEDE2000 perceptual separation (`>= 16.0`) across 33 adjacent token pairs.
- **Multi-Language Support:** Consistent Semantic and TextMate highlighting across Python, TypeScript/JavaScript, Rust, C/C++, Go, HTML/CSS/SCSS, JSON, YAML, TOML, and Markdown.
- **Complete Workbench UI:** Harmonized Sticky Scroll headers, hover and autocomplete popups, menus, command palette, legible links and ghost text, Git decorations, diagnostics, calm bracket highlights, and a full 16-color integrated terminal ANSI palette.

---

## Color Palette

| Role | Color | Hex |
| :--- | :---: | :--- |
| Editor Background | ![#1c2130](https://placehold.co/15x15/1c2130/1c2130.png) | `#1c2130` |
| Sidebar & Terminal | ![#171b26](https://placehold.co/15x15/171b26/171b26.png) | `#171b26` |
| Activity / Title Bar | ![#131722](https://placehold.co/15x15/131722/131722.png) | `#131722` |
| Foreground & Variables | ![#e2e8f2](https://placehold.co/15x15/e2e8f2/e2e8f2.png) | `#e2e8f2` |
| Keywords | ![#c98eff](https://placehold.co/15x15/c98eff/c98eff.png) | `#c98eff` |
| Functions & Methods | ![#5ea8ff](https://placehold.co/15x15/5ea8ff/5ea8ff.png) | `#5ea8ff` |
| Classes & Custom Types | ![#f0d26e](https://placehold.co/15x15/f0d26e/f0d26e.png) | `#f0d26e` |
| Built-in Types & String Prefixes | ![#58d5ed](https://placehold.co/15x15/58d5ed/58d5ed.png) | `#58d5ed` |
| Strings | ![#a9db70](https://placehold.co/15x15/a9db70/a9db70.png) | `#a9db70` |
| Docstrings | ![#82ab78](https://placehold.co/15x15/82ab78/82ab78.png) | `#82ab78` |
| Numbers, Constants & Enums | ![#f59856](https://placehold.co/15x15/f59856/f59856.png) | `#f59856` |
| Booleans & Language Constants | ![#f26176](https://placehold.co/15x15/f26176/f26176.png) | `#f26176` |
| Decorators, Macros & Escapes | ![#f07ec8](https://placehold.co/15x15/f07ec8/f07ec8.png) | `#f07ec8` |
| Parameters | ![#faa79e](https://placehold.co/15x15/faa79e/faa79e.png) | `#faa79e` |
| Self / This / Super | ![#92a9c8](https://placehold.co/15x15/92a9c8/92a9c8.png) | `#92a9c8` |
| Properties & Config Keys | ![#4cd4a3](https://placehold.co/15x15/4cd4a3/4cd4a3.png) | `#4cd4a3` |
| Modules & Namespaces | ![#bccbe2](https://placehold.co/15x15/bccbe2/bccbe2.png) | `#bccbe2` |
| Operators | ![#7db4e0](https://placehold.co/15x15/7db4e0/7db4e0.png) | `#7db4e0` |
| Comments | ![#74829e](https://placehold.co/15x15/74829e/74829e.png) | `#74829e` |

---

## Installation

### Option 1: Install from GitHub Releases (`.vsix`)

1. Download the latest `qamari-theme-*.vsix` package from [GitHub Releases](https://github.com/HaySamaD/Qamari/releases/latest).
2. Install via terminal:

   ```bash
   code --install-extension qamari-theme-*.vsix
   ```

   Or in VS Code: open **Extensions** (`Ctrl+Shift+X`) → click **`...`** → **Install from VSIX...**

### Option 2: Build from Source (Python 3, no Node.js required)

```bash
git clone https://github.com/HaySamaD/Qamari.git
cd Qamari
python3 build_vsix.py
code --install-extension qamari-theme-*.vsix --force
```

Activate via `Ctrl+K Ctrl+T` → choose **Qamari** or **Qamari Italic**.

---

## Recommended Font & Settings

Qamari is tuned for **JetBrainsMono Nerd Font** with ligatures enabled:

1. Download **JetBrainsMono** from [Nerd Fonts Releases](https://www.nerdfonts.com/font-downloads) and install the `.ttf` files on your system.
2. Add the following to your VS Code `settings.json`:

```json
{
    "workbench.colorTheme": "Qamari",
    "editor.fontFamily": "'JetBrainsMono Nerd Font', 'JetBrains Mono', Consolas, monospace",
    "editor.fontLigatures": true,
    "editor.semanticHighlighting.enabled": "configuredByTheme"
}
```

*(Switch `"workbench.colorTheme"` to `"Qamari Italic"` if you prefer selective italic emphasis.)*

---

## Development & Contributing

All theme files under `themes/` are generated automatically from modular Python palettes in `src/palettes/` and verified by automated WCAG contrast and CIEDE2000 perceptual separation checks before packaging. See [CONTRIBUTING.md](CONTRIBUTING.md) for architecture details and contribution guidelines.

---

## License

Released under the [MIT License](LICENSE).
