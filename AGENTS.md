# Repository Guidelines

This repository generates a Typst font catalog PDF from the fonts installed on your system. The tooling is small and script-driven, so keep changes focused and reproducible.

## Project Structure & Module Organization
- `scriptorium.py` is the generator that discovers fonts via `typst fonts` and writes a `.typ` catalog.
- `specimina.typ` is a sample generated output; treat it as derived content when regenerating.
- `Makefile` provides build helpers; `README.md` documents usage and requirements.
- Generated outputs are `fonts_check.typ` and `fonts_check.pdf` (default names used by the script and Makefile).

## Build, Test, and Development Commands
- `make generate` runs the generator (currently wired to `python3 generate_fonts_catalog.py`; update the Makefile or run `python3 scriptorium.py` if you keep the current script name).
- `make compile-fonts` generates and compiles `fonts_check.typ` into `fonts_check.pdf` via Typst.
- `make open` opens the PDF in Okular.
- `make clean` removes generated `.typ` and `.pdf` files.

## Coding Style & Naming Conventions
- Python code uses 4-space indentation and `snake_case` for functions/variables; keep constants in `UPPER_SNAKE_CASE` (see `UI_TEXT`, `TEST_TEXT`).
- Keep UI strings localized in `UI_TEXT` and sample strings in `TEST_TEXT`; add keys for both `ru` and `en` when extending text.
- Prefer explicit filenames like `fonts_check.typ` and `fonts_check.pdf`; if you add new outputs, mirror the `.typ`/`.pdf` pairing.

## Testing Guidelines
- No automated tests exist. Validate changes by running `python3 scriptorium.py` and `typst compile fonts_check.typ`, then open the PDF to confirm layout, font count, and sample text.
- If you change formatting logic, spot-check multiple fonts (serif, sans, mono, and emoji if available).

## Commit & Pull Request Guidelines
- There is no established commit history in this repository; use short, imperative subjects (e.g., "Fix Typst output naming") and include a brief body for non-trivial changes.
- PRs should include a summary, run instructions, and (when output changes) a sample `fonts_check.pdf` or a note describing visible differences.

## Configuration & Localization Tips
- Dependencies: Python 3 and Typst; Okular is optional for viewing. Verify with `python3 --version` and `typst --version`.
- Use `scriptorium.py --ui-lang en --test-langs en -o fonts_check.typ` to generate an English-only catalog or change output paths.
