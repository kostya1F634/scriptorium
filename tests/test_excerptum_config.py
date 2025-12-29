import pytest

from src.config.excerptum_config import ExcerptumConfig


class ExitStub:
    def fail(self, message):
        raise RuntimeError(message)


def test_excerptum_config_reads_list(tmp_path):
    config = tmp_path / "excerptum.toml"
    config.write_text('excerptum = ["base", "sizes"]\n', encoding="utf-8")
    excerptums = ExcerptumConfig(config, ExitStub()).excerptums()
    assert excerptums == ("base", "sizes")


def test_excerptum_config_rejects_unknown(tmp_path):
    config = tmp_path / "excerptum.toml"
    config.write_text('excerptum = ["unknown"]\n', encoding="utf-8")
    with pytest.raises(RuntimeError, match="Unknown excerptum name"):
        ExcerptumConfig(config, ExitStub()).excerptums()
