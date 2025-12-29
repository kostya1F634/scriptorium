import pytest

from src.io.file_storage import _JsonDocument, _TomlDocument, _TomlLists


class ExitStub:
    def fail(self, message):
        raise RuntimeError(message)


def test_toml_lists_parses_comments():
    payload = """
    # comment
    fonts = ["A", "B"] # trailing
    fonts_re = ["Sans"]
    """
    data = _TomlLists(payload, ExitStub(), "inline").content()
    assert data["fonts"] == ["A", "B"]
    assert data["fonts_re"] == ["Sans"]


def test_toml_document_missing_file(tmp_path):
    path = tmp_path / "missing.toml"
    with pytest.raises(RuntimeError, match="File not found"):
        _TomlDocument(path, ExitStub()).content()


def test_json_document_invalid(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(RuntimeError, match="Failed to parse JSON"):
        _JsonDocument(path, ExitStub()).content()
