from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MANUSCRIPTS_DIR = ROOT_DIR / "manuscripts"
UI_FILENAME = "ui.json"
EXCERPTUM_DIRNAME = "excerptum"
EXCERPTUM_CONFIG = ROOT_DIR / "excerptum.toml"
FONTS_CONFIG = ROOT_DIR / "fonts.toml"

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
REQUIRED_EXCERPTUM_FIELDS = {
    "base": ["label", "pangram"],
    "styles": [
        "label",
        "bold",
        "italic",
        "bold_italic",
        "underlined",
        "strikethrough",
    ],
    "sizes": ["label", "small", "normal", "large", "heading"],
    "practical": ["label", "text"],
    "symbols": ["label", "text"],
}
