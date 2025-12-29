import json

import pytest

from src.manuscripts.manuscripts_repo import Manuscripts


class ExitStub:
    def fail(self, message):
        raise RuntimeError(message)


def test_manuscripts_loads_language_pack(tmp_path):
    base_dir = tmp_path / "manuscripts"
    excerptum_dir = base_dir / "en" / "excerptum"
    excerptum_dir.mkdir(parents=True)
    ui = {
        "title": "Title",
        "subtitle": "Subtitle",
        "auto_generated": "Auto",
        "total_fonts": "Total fonts:",
        "description": "Desc",
        "toc_title": "Contents",
        "samples_heading": "Samples",
    }
    (base_dir / "en" / "ui.json").write_text(json.dumps(ui), encoding="utf-8")
    base = {"label": "Base", "pangram": "Pangram"}
    (excerptum_dir / "base.json").write_text(json.dumps(base), encoding="utf-8")
    manuscripts = Manuscripts(base_dir, ("base",), ExitStub())
    assert manuscripts.languages() == ("en",)
    pack = manuscripts.pack("en")
    assert pack.excerptum("base").value("pangram") == "Pangram"
    assert pack.label("Base") == "Base (EN)"


def test_manuscripts_unknown_language(tmp_path):
    base_dir = tmp_path / "manuscripts"
    excerptum_dir = base_dir / "en" / "excerptum"
    excerptum_dir.mkdir(parents=True)
    ui = {
        "title": "Title",
        "subtitle": "Subtitle",
        "auto_generated": "Auto",
        "total_fonts": "Total fonts:",
        "description": "Desc",
        "toc_title": "Contents",
        "samples_heading": "Samples",
    }
    (base_dir / "en" / "ui.json").write_text(json.dumps(ui), encoding="utf-8")
    base = {"label": "Base", "pangram": "Pangram"}
    (excerptum_dir / "base.json").write_text(json.dumps(base), encoding="utf-8")
    manuscripts = Manuscripts(base_dir, ("base",), ExitStub())
    with pytest.raises(RuntimeError, match="Language not found"):
        manuscripts.pack("ru")
