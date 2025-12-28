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
make compile-fonts

# Open the PDF in Okular
make open
```

## Step-by-Step Usage

1. **Generate and compile**:
   ```bash
   make generate
   # or
   uv run python scriptorium.py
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
   make compile-fonts
   ```
   Regenerates the catalog and recompiles the PDF.

## Language Options

The generator supports choosing the UI language and the sample languages:

```bash
# Russian UI, Russian + English samples (default)
uv run python scriptorium.py

# English UI, Russian + English samples
uv run python scriptorium.py --ui-lang en

# Only Russian samples
uv run python scriptorium.py --test-langs ru

# Only English samples
uv run python scriptorium.py --test-langs en

# Fully English catalog
uv run python scriptorium.py --ui-lang en --test-langs en

# Full help
uv run python scriptorium.py --help
```

**Options:**
- `--ui-lang {ru,en}` - UI language (titles, descriptions)
- `--test-langs {ru,en} ...` - sample languages (one or more)
- `-o, --output FILE` - output name (default: `specimina/specimina.typ`)

## Project Layout

```
scriptorium/
├── README.md                      # This file
├── scriptorium.py                 # CLI entrypoint
├── src/
│   ├── app_runner.py              # App orchestration
│   ├── cli_options.py             # CLI parsing and defaults
│   ├── console_io.py              # Console output and errors
│   ├── file_storage.py            # JSON and output file helpers
│   ├── project_settings.py        # Paths and constants
│   ├── manuscripts_repo.py        # Manuscripts + language packs
│   └── typst_renderer.py          # Typst rendering + compile
├── manuscripts/                   # Language snippets
│   ├── ru/
│   │   ├── ui.json
│   │   └── samples.json
│   └── en/
│       ├── ui.json
│       └── samples.json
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
| `make generate` | Generates `specimina/specimina.typ` and compiles `specimina/specimina.pdf` |
| `make compile-fonts` | Same as `make generate` |
| `make open` | Opens the PDF in Okular |
| `make clean` | Removes generated files |

## What the Samples Include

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
   - Reads `manuscripts/<lang>/ui.json` and `manuscripts/<lang>/samples.json`
   - Calls `typst fonts` to collect available fonts
   - Builds Typst content (title page, outline, `font-sample()` function)
   - Writes `specimina/specimina.typ` and compiles `specimina/specimina.pdf` via `typst compile`

2. **Typst compilation (Python-driven)**:
   - Runs from `src/typst_renderer.py`
   - Compiles the generated `.typ` into `specimina/specimina.pdf`

## Notes

- **Variable fonts**: Some fonts may be partially supported by Typst. This does not block generation.
- **Compile time**: Large font sets can take 10-30 seconds to compile.
- **Auto refresh**: Each run refreshes the font list.

## Refreshing the Catalog

After installing new fonts:

```bash
make clean
make compile-fonts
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
make generate
# If the issue persists, run a diagnostic compile:
typst compile specimina/specimina.typ --diagnostic-format=short
```

## License

This tool is part of a coursework project and is free to use for educational purposes.
