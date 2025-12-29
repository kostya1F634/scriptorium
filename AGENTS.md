# Repository Guidelines

This repository generates a Typst PDF catalog of all fonts visible to Typst. Keep changes focused on the generator and sample text quality.

## Project Structure & Module Organization
- `scriptorium.py` is the CLI entry point; core logic lives in `src/app_runner.py` and related modules.
- `configuratio/excerptum.toml` selects which sample sections are included and in what order.
- `configuratio/fonts.toml` optionally constrains which fonts are rendered.
- `configuratio/ordinatio.toml` defines UI language, sample languages, and output paths.
- `src/fonts_selection.py` and `src/specimina_build.py` encapsulate font filtering and the build pipeline.
- `manuscripts/` holds example text snippets by language (e.g., `manuscripts/ru/excerptum/`, `manuscripts/en/excerptum/`).
- `specimina/` stores generated outputs: `specimina/specimina.typ` and `specimina/specimina.pdf`.
- `README.md` and `Makefile` document usage and expected output paths.

## Build, Test, and Development Commands
- `uv run scriptorium.py` reads `configuratio/ordinatio.toml`, generates `specimina/specimina.typ`, and compiles `specimina/specimina.pdf`.
- `make compile` runs generation + compilation; `make open` opens the PDF in the default viewer; `make clean` removes generated files.
- `make help` shows usage and configuration via `uv run scriptorium.py --help`.

## Coding Style & Naming Conventions
- Python uses 4-space indentation, `snake_case` for functions/variables, and `UPPER_SNAKE_CASE` for constants.
- Follow the Elegant Objects approach used in `src/app_runner.py` and related modules: prefer small, immutable classes and avoid static helpers.
- Keep localization and sample text grouped by language; add new language content under `manuscripts/<lang>/` and keep keys consistent in JSON.
- When adding a new sample section, update `configuratio/excerptum.toml`, add `manuscripts/<lang>/excerptum/<section>.json`, extend validation in `src/project_settings.py`, and render it in `src/typst_renderer.py`.
- Prefer explicit output names (`specimina/specimina.typ`, `specimina/specimina.pdf`) to keep scripts and docs aligned.

## Testing Guidelines
- Run `uv run pytest` for unit coverage of config parsing, font selection, and rendering helpers.
- Run `make coverage` to see line coverage (`pytest --cov=src --cov-report=term-missing`).
- Validate changes by generating and compiling the catalog, then open the PDF to confirm layout, font count, and sample coverage.
- When touching sample content, spot-check a mix of serif, sans, mono, and symbol-heavy fonts.

## Commit & Pull Request Guidelines
- Git history has only an initial commit; use short, imperative subjects (e.g., "Refine sample text blocks") and add a brief body for non-trivial changes.
- PRs should include a summary, repro steps, and (if output changes) a sample PDF or screenshots.

## Configuration & Dependencies
- Requires Python 3, uv, and Typst; any default PDF viewer is optional for viewing. Verify with `python3 --version`, `uv --version`, and `typst --version`.
