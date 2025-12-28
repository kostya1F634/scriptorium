from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MANUSCRIPTS_DIR = ROOT_DIR / "manuscripts"
UI_FILENAME = "ui.json"
SAMPLES_FILENAME = "samples.json"

DEFAULT_UI_LANG = "ru"
DEFAULT_TEST_LANGS = ["ru", "en"]
DEFAULT_OUTPUT = "specimina/specimina.typ"

REQUIRED_UI_KEYS = [
    "title",
    "subtitle",
    "auto_generated",
    "total_fonts",
    "description",
    "toc_title",
    "samples_heading",
]
REQUIRED_SAMPLE_KEYS = [
    "base_label",
    "styles_label",
    "sizes_label",
    "practical_label",
    "symbols_label",
    "pangram",
    "bold",
    "italic",
    "bold_italic",
    "underlined",
    "strikethrough",
    "small",
    "normal",
    "large",
    "heading",
    "practical",
    "symbols",
]
