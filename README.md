# Typst Font Catalog

Automatic generator of a PDF catalog for every font available to Typst. Each font is rendered with the same set of samples so you can compare styles, glyph coverage, and overall texture.

## Overview

The tool creates a PDF catalog of all fonts visible to Typst. Each entry includes:

- Russian and English pangrams
- Style variants: bold, italic, bold-italic, underline, strikethrough
- Size samples: 8pt, 10pt, 12pt, 14pt
- Practical text blocks with numbers, punctuation, and contacts
- Symbols and math-friendly glyphs

## Quick Start

```bash
# Generate and compile the catalog
make compile

# Open the PDF in the default viewer
make open
```

## Step-by-Step Usage

1. **Generate and compile**:
   ```bash
   make compile
   # or
   uv run scriptorium.py
   ```
   Creates `specimina/specimina.typ` and compiles `specimina/specimina.pdf`.

2. **Open the PDF**:
   ```bash
   make open
   ```
   Opens `specimina/specimina.pdf` in the default PDF viewer.

3. **Full rebuild**:
   ```bash
   make clean
   make compile
   ```
   Regenerates the catalog and recompiles the PDF.

## Runtime Configuration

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

For quick reference:
```bash
uv run scriptorium.py --help
```

## Sample Excerptum Configuration

`configuratio/excerptum.toml` controls which sample sections are included and their order. Example:

```toml
excerptum = [
  "base",
  "styles",
  "sizes",
  "practical",
  "symbols",
]
```

Supported sections: `base`, `styles`, `sizes`, `practical`, `symbols`.

Each excerptum is stored as a JSON file under `manuscripts/<lang>/excerptum/<excerptum>.json` and must include a `label` plus the fields required by that section (for example `pangram` for `base`, or `bold/italic/...` for `styles`).

## Fonts Filter Configuration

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

## Project Layout

```
scriptorium/
├── README.md                      # This file
├── configuratio/
│   ├── excerptum.toml             # Sample section configuration
│   ├── fonts.toml                 # Optional font filter
│   └── ordinatio.toml             # Runtime options (languages, output)
├── scriptorium.py                 # CLI entrypoint
├── src/
│   ├── app_runner.py              # App orchestration
│   ├── console_io.py              # Console output and errors
│   ├── file_storage.py            # JSON and output file helpers
│   ├── excerptum_config.py        # Sample section configuration
│   ├── fonts_config.py            # Font filter configuration
│   ├── fonts_selection.py         # Font selection pipeline
│   ├── ordinatio_config.py        # Runtime options from configuratio/ordinatio.toml
│   ├── specimina_build.py         # Write/compile/report pipeline
│   ├── project_settings.py        # Paths and constants
│   ├── manuscripts_repo.py        # Manuscripts + language packs
│   └── typst_renderer.py          # Typst rendering + compile
├── manuscripts/                   # Language snippets
│   ├── ru/
│   │   ├── ui.json
│   │   └── excerptum/
│   │       ├── base.json
│   │       ├── styles.json
│   │       ├── sizes.json
│   │       ├── practical.json
│   │       └── symbols.json
│   └── en/
│       ├── ui.json
│       └── excerptum/
│           ├── base.json
│           ├── styles.json
│           ├── sizes.json
│           ├── practical.json
│           └── symbols.json
├── Makefile                       # Build convenience
├── specimina/                     # Generated outputs
│   ├── specimina.typ              # Generated Typst (auto)
│   └── specimina.pdf              # Compiled catalog (auto)
```

## Requirements

- **Python 3.6+** - generator runtime
- **Typst** - document compilation
- **uv** - running and managing dependencies
- **Default PDF viewer** (optional) - any system PDF app

Verify installation:
```bash
python3 --version
typst --version
uv --version
```

## Available Commands

| Command | Description |
|---------|-------------|
| `make compile` | Generates `specimina/specimina.typ` and compiles `specimina/specimina.pdf` |
| `make help` | Shows CLI help via `uv run scriptorium.py --help` |
| `make open` | Opens the PDF in the default viewer |
| `make clean` | Removes generated files |

## Testing

Run unit tests with:

```bash
uv run pytest
```

Coverage report:

```bash
make coverage
```

## What the Samples Include

The list below reflects the default `configuratio/excerptum.toml`. Toggle sections there to include or exclude them.

### Base Text
```
Съешь ещё этих мягких французских булок, да выпей чаю.
The quick brown fox jumps over the lazy dog.
```

### Styles
- **Bold**
- *Italic*
- ***Bold Italic***
- <u>Underlined</u>
- ~~Strikethrough~~

### Sizes
- Small (8pt)
- Normal (10pt)
- Large (12pt)
- Heading (14pt)

### Practical Text
```
В письме от 12.06.2024 мы подтвердили заказ № 42 и отметили, что *сроки* сдвинулись на _две недели_.
В финальном отчете есть *_{жирный курсив}_*, #underline[подчеркнутые слова] и #strike[исправления], плюс символы: 2×3≈6, 7÷2=3.5, 50% = 1/2, α→β. Контакты: info@company.ru, +7-900-123-45-67; сумма счета — 1 234,56 ₽ (скидка 15%), © ® ™, «кавычки».

On 12 Jun 2024 we confirmed order No. 42 and noted that *deadlines* slipped by _two weeks_.
The final brief includes *_{bold italic}_*, #underline[underlined words] and #strike[revisions], plus symbols: 2×3≈6, 7÷2=3.5, 50% = 1/2, α→β. Contact: support@example.com, +1-800-123-4567; invoice total — $1,234.56 (15% discount), © ® ™, “quotes”.
```

### Symbols
```
0123456789
+ - × ÷ = ≠ ≈ ± ∞ √ ∑ ∫
% № ° § ¶ © ® ™
α β γ δ ε π σ ω
« » " " ' '
```

## How It Works

1. **scriptorium.py / src/app_runner.py**:
   - Reads `configuratio/ordinatio.toml` for UI language, sample languages, and output path
   - Reads `configuratio/excerptum.toml` to determine which sample sections to render
   - Loads `manuscripts/<lang>/ui.json` and `manuscripts/<lang>/excerptum/<excerptum>.json`
   - Calls `typst fonts` to collect available fonts
   - Applies include/exclude filters from `configuratio/fonts.toml` if provided
   - Builds Typst content (title page, outline, `font-sample()` function)
   - Writes `specimina/specimina.typ` and compiles `specimina/specimina.pdf` via `typst compile`

2. **Typst compilation (Python-driven)**:
   - Runs from `src/typst_renderer.py`
   - Compiles the generated `.typ` into `specimina/specimina.pdf`

## Notes

- **Variable fonts**: Some fonts may not be fully supported by Typst. This does not block generation.
- **Compile time**: Large font sets can take 10-30 seconds to compile.
- **Auto refresh**: Each run refreshes the font list.

## Refreshing the Catalog

After installing new fonts:

```bash
make clean
make compile
```

## Troubleshooting

**Problem**: `typst: command not found`
```bash
# Install Typst:
# https://github.com/typst/typst
```

**Problem**: Typst compilation error
```bash
# Regenerate the file:
make clean
make compile
# If the issue persists, run a diagnostic compile:
typst compile specimina/specimina.typ --diagnostic-format=short
```

## License

This tool belongs to a coursework project and is free to use for educational purposes.
