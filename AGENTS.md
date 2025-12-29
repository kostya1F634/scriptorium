# Repository Guidelines

This repository generates a Typst PDF catalog of all fonts visible to Typst. Keep changes focused on the generator and sample text quality.

## Project Structure & Module Organization
- `scriptorium.py` is the CLI entry point; core logic lives in `src/app_runner.py` and related modules.
- `excerptum.toml` selects which sample sections are included and in what order.
- `fonts.toml` optionally constrains which fonts are rendered.
- `src/fonts_selection.py` and `src/specimina_build.py` encapsulate font filtering and the build pipeline.
- `manuscripts/` holds example text snippets by language (e.g., `manuscripts/ru/excerptum/`, `manuscripts/en/excerptum/`).
- `specimina/` stores generated outputs: `specimina/specimina.typ` and `specimina/specimina.pdf`.
- `README.md` and `Makefile` document usage and expected output paths.

## Build, Test, and Development Commands
- `uv run scriptorium.py` generates `specimina/specimina.typ` and compiles `specimina/specimina.pdf`.
- `make compile` runs generation + compilation; `make open` opens the PDF; `make clean` removes generated files.
- `make help` shows CLI usage via `uv run scriptorium.py --help`.

## Coding Style & Naming Conventions
- Python uses 4-space indentation, `snake_case` for functions/variables, and `UPPER_SNAKE_CASE` for constants.
- Follow the Elegant Objects approach used in `src/app_runner.py` and related modules: prefer small, immutable classes and avoid static helpers.
- Keep localization and sample text grouped by language; add new language content under `manuscripts/<lang>/` and keep keys consistent in JSON.
- When adding a new sample section, update `excerptum.toml`, add `manuscripts/<lang>/excerptum/<section>.json`, extend validation in `src/project_settings.py`, and render it in `src/typst_renderer.py`.
- Prefer explicit output names (`specimina/specimina.typ`, `specimina/specimina.pdf`) to keep scripts and docs aligned.

## Testing Guidelines
- No automated tests exist. Validate changes by generating and compiling the catalog, then open the PDF to confirm layout, font count, and sample coverage.
- When touching sample content, spot-check a mix of serif, sans, mono, and symbol-heavy fonts.

## Commit & Pull Request Guidelines
- Git history has only an initial commit; use short, imperative subjects (e.g., "Refine sample text blocks") and add a brief body for non-trivial changes.
- PRs should include a summary, repro steps, and (if output changes) a sample PDF or screenshots.

## Configuration & Dependencies
- Requires Python 3, uv, and Typst; Okular is optional for viewing. Verify with `python3 --version`, `uv --version`, and `typst --version`.
