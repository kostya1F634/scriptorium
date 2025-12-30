from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
MANUSCRIPTS_DIR = ROOT_DIR / "manuscripts"
UI_FILENAME = "ui.json"
EXCERPTUM_DIRNAME = "excerptum"
CONFIG_DIR = ROOT_DIR / "configuratio"
EXCERPTUM_CONFIG = CONFIG_DIR / "excerptum.toml"
FONTS_CONFIG = CONFIG_DIR / "fonts.toml"
ORDINATIO_CONFIG = CONFIG_DIR / "ordinatio.toml"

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
    "kerning": ["label", "text"],
    "legibility": ["label", "text"],
    "tracking": ["label", "text"],
    "practical": ["label", "text"],
    "symbols": ["label", "text"],
}
