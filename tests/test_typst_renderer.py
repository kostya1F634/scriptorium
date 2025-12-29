import subprocess
from pathlib import Path

import pytest

from src.render.typst_renderer import (
    TypstCompiler,
    TypstFonts,
    _FontBlocks,
    _FontSamples,
)


class ExcerptumStub:
    def __init__(self, label, values):
        self._label = label
        self._values = dict(values)

    def label(self):
        return self._label

    def value(self, key):
        return self._values[key]


class LanguageStub:
    def __init__(self, excerptums):
        self._excerptums = dict(excerptums)

    def excerptum(self, name):
        return self._excerptums[name]


class UiPackStub:
    def __init__(self, excerptums):
        self._excerptums = dict(excerptums)

    def excerptum(self, name):
        return self._excerptums[name]


class ExitStub:
    def fail(self, message):
        raise RuntimeError(message)


def test_font_samples_render_tables_and_linebreak():
    ui_pack = UiPackStub(
        {
            "base": ExcerptumStub("Base", {"pangram": "UI pangram"}),
            "styles": ExcerptumStub("Styles", {}),
            "sizes": ExcerptumStub("Sizes", {}),
            "practical": ExcerptumStub("Practical", {"text": "UI practical"}),
            "symbols": ExcerptumStub("Symbols", {"text": "UI symbols"}),
        }
    )
    ru = LanguageStub(
        {
            "base": ExcerptumStub("Base", {"pangram": "RU pangram"}),
            "styles": ExcerptumStub(
                "Styles",
                {
                    "bold": "Bold",
                    "italic": "Italic",
                    "bold_italic": "BoldItalic",
                    "underlined": "Underlined",
                    "strikethrough": "Strike",
                },
            ),
            "sizes": ExcerptumStub(
                "Sizes",
                {
                    "small": "Small",
                    "normal": "Normal",
                    "large": "Large",
                    "heading": "Heading",
                },
            ),
            "practical": ExcerptumStub("Practical", {"text": "RU practical"}),
        }
    )
    en = LanguageStub(
        {
            "base": ExcerptumStub("Base", {"pangram": "EN pangram"}),
            "styles": ExcerptumStub(
                "Styles",
                {
                    "bold": "Bold",
                    "italic": "Italic",
                    "bold_italic": "BoldItalic",
                    "underlined": "Underlined",
                    "strikethrough": "Strike",
                },
            ),
            "sizes": ExcerptumStub(
                "Sizes",
                {
                    "small": "Small",
                    "normal": "Normal",
                    "large": "Large",
                    "heading": "Heading",
                },
            ),
            "practical": ExcerptumStub("Practical", {"text": "EN practical"}),
        }
    )
    samples = _FontSamples(
        (ru, en), ("base", "styles", "sizes", "practical", "symbols"), ui_pack
    )
    typst = samples.typst()
    assert "#linebreak()" in typst
    assert "columns: (1fr, 1fr, 1fr, 1fr, 1fr)" in typst
    assert "columns: (1fr, 1fr, 1fr, 1fr)" in typst
    assert "[|]" not in typst


def test_font_blocks_numbered():
    blocks = _FontBlocks(("Alpha", "Beta"))
    typst = blocks.typst()
    assert "== 1 Alpha" in typst
    assert "== 2 Beta" in typst


def test_typst_fonts_parses_output(monkeypatch):
    def fake_run(*_args, **_kwargs):
        return subprocess.CompletedProcess([], 0, stdout="Font A\nFont B\n")

    monkeypatch.setattr(subprocess, "run", fake_run)
    fonts = TypstFonts(ExitStub()).fonts()
    assert fonts == ("Font A", "Font B")


def test_typst_compiler_reports_failure(monkeypatch):
    def fake_run(*_args, **_kwargs):
        raise subprocess.CalledProcessError(
            1,
            ["typst", "compile"],
            output="out",
            stderr="boom",
        )

    monkeypatch.setattr(subprocess, "run", fake_run)
    with pytest.raises(RuntimeError) as exc:
        TypstCompiler(ExitStub()).compile(Path("in.typ"), Path("out.pdf"))
    message = str(exc.value)
    assert "Typst compilation failed" in message
    assert "boom" in message
