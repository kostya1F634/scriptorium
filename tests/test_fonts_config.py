import pytest

from src.config.fonts_config import FontsConfig


class ExitStub:
    def __init__(self):
        self.message = None

    def fail(self, message):
        self.message = message
        raise RuntimeError(message)


def test_fonts_config_selects_explicit_fonts(tmp_path):
    config = tmp_path / "fonts.toml"
    config.write_text(
        'fonts = ["Font A", "Font B"]\n',
        encoding="utf-8",
    )
    selection = FontsConfig(config, ExitStub()).selection(
        ("Font A", "Font B", "Font C")
    )
    assert selection == ("Font A", "Font B")


def test_fonts_config_applies_regex_and_excludes(tmp_path):
    config = tmp_path / "fonts.toml"
    config.write_text(
        "\n".join(
            [
                "fonts = []",
                'fonts_re = ["Sans"]',
                'fonts_exclude = ["Sans Heavy"]',
                'fonts_re_exclude = ["Condensed"]',
                "",
            ]
        ),
        encoding="utf-8",
    )
    selection = FontsConfig(config, ExitStub()).selection(
        ("Sans Regular", "Sans Condensed", "Sans Heavy", "Serif")
    )
    assert selection == ("Sans Regular",)


def test_fonts_config_excludes_all_raises(tmp_path):
    config = tmp_path / "fonts.toml"
    config.write_text(
        "\n".join(
            [
                "fonts = []",
                'fonts_re = ["Sans"]',
                'fonts_re_exclude = ["Sans"]',
                "",
            ]
        ),
        encoding="utf-8",
    )
    with pytest.raises(RuntimeError, match="All fonts excluded"):
        FontsConfig(config, ExitStub()).selection(("Sans Regular",))
