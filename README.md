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

# Open the PDF in Okular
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
   Opens `specimina/specimina.pdf` in Okular.

3. **Full rebuild**:
   ```bash
   make clean
   make compile
   ```
   Regenerates the catalog and recompiles the PDF.

## Language Options

The generator supports choosing the UI language and the sample languages:

```bash
# English UI, Russian + English samples (default)
uv run scriptorium.py

# English UI, Russian + English samples
uv run scriptorium.py --ui-lang en

# Only Russian samples
uv run scriptorium.py --test-langs ru

# Only English samples
uv run scriptorium.py --test-langs en

# Fully English catalog
uv run scriptorium.py --ui-lang en --test-langs en

# Full help
uv run scriptorium.py --help
```

**Options:**
- `--ui-lang {ru,en}` - UI language (titles, descriptions)
- `--test-langs {ru,en} ...` - sample languages (one or more)
- `-o, --output FILE` - output name (default: `specimina/specimina.typ`)

## Sample Excerptum Configuration

`excerptum.toml` controls which sample sections are included and their order. Example:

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

`fonts.toml` lets you limit the catalog to a specific set of fonts. When `fonts` is empty, all fonts returned by `typst fonts` are used unless `fonts_re` is set.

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
├── excerptum.toml                 # Sample section configuration
├── fonts.toml                     # Optional font filter
├── scriptorium.py                 # CLI entrypoint
├── src/
│   ├── app_runner.py              # App orchestration
│   ├── cli_options.py             # CLI parsing and defaults
│   ├── console_io.py              # Console output and errors
│   ├── file_storage.py            # JSON and output file helpers
│   ├── excerptum_config.py        # Sample section configuration
│   ├── fonts_config.py            # Font filter configuration
│   ├── fonts_selection.py         # Font selection pipeline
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
- **Okular** (optional) - PDF viewer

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
| `make open` | Opens the PDF in Okular |
| `make clean` | Removes generated files |

## What the Samples Include

The list below reflects the default `excerptum.toml`. Toggle sections there to include or exclude them.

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
Цена товара: 1234.56 руб. (скидка 15%)
Телефон: +7-900-123-45-67
Email: info@company.ru

Product price: $1234.56 USD (15% discount)
Phone: +1-800-123-4567
Contact: support@example.com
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
   - Reads `excerptum.toml` to determine which sample sections to render
   - Loads `manuscripts/<lang>/ui.json` and `manuscripts/<lang>/excerptum/<excerptum>.json`
   - Calls `typst fonts` to collect available fonts
   - Applies include/exclude filters from `fonts.toml` if provided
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
