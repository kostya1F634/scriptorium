# 🗂️ Typst Font Catalog

Automatic generator of a PDF catalog for every font available to Typst. Each font is rendered with the same set of samples so you can compare styles, glyph coverage, and overall texture.

## 🔎 Overview

The tool creates a PDF catalog of all fonts visible to Typst. Each entry includes:

- Russian and English pangrams
- Style variants: bold, italic, bold-italic, underline, strikethrough
- Size samples: 8pt, 10pt, 12pt, 14pt
- Practical text blocks with numbers, punctuation, and contacts
- Symbols and math-friendly glyphs

## ✅ Requirements

- **Typst** - document compilation
- **uv** - running and managing dependencies
- **make** - running the helper commands
- **Default PDF viewer** (optional) - any system PDF app

Verify installation:
```bash
typst --version
uv --version
```

## ⚡ Quick Start

```bash
# Install dependencies
make sync

# Generate and compile the catalog
make compile

# Open the PDF in the default viewer
make open
```

## ⚙️ Runtime Configuration

Runtime options live in `configuratio/ordinatio.toml` (no command-line parameters). Example:

```toml
ui_lang = "en"
test_langs = ["ru", "en"]
output = "specimina/specimina.typ"
```

**Fields:**
- `ui_lang` - UI language for labels and headings (must exist under `manuscripts/`).
- `test_langs` - sample languages to include (one or more).
- `output` - Typst output path; the PDF is generated next to it.

## 🧩 Sample Excerptum Configuration

`configuratio/excerptum.toml` controls which sample sections are included and their order. Example:

```toml
excerptum = [
  "base",
  "styles",
  "sizes",
  "kerning",
  "legibility",
  "tracking",
  "practical",
  "symbols",
]
```

Supported sections: `base`, `styles`, `sizes`, `kerning`, `legibility`, `tracking`, `practical`, `symbols`.

Each excerptum is stored as a JSON file under `manuscripts/<lang>/excerptum/<excerptum>.json` and must include a `label` plus the fields required by that section (for example `pangram` for `base`, or `bold/italic/...` for `styles`).

## 🔤 Fonts Filter Configuration

`configuratio/fonts.toml` lets you limit the catalog to a specific set of fonts. When `fonts` is empty, all fonts returned by `typst fonts` are used unless `fonts_re` is set.

```toml
fonts = [
  "Fedra Sans Pro Book",
  "IBM Plex Mono",
]

fonts_re = [
  ".*Sans.*",
  ".*Mono.*",
]

fonts_exclude = [
  "Noto Sans",
]

fonts_re_exclude = [
  ".*Italic.*",
]
```

Priority: if `fonts` has entries, `fonts_re` is ignored. If `fonts` is empty, `fonts_re` selects matching fonts. Exclusions (`fonts_exclude`, `fonts_re_exclude`) always apply after selection.

## 📜 License

This tool belongs to a coursework project and is free to use for educational purposes.
