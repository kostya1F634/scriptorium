import pytest

from src.ordinatio_config import OrdinatioConfig


class ExitStub:
    def __init__(self):
        self.message = None

    def fail(self, message):
        self.message = message
        raise RuntimeError(message)


class ConsoleStub:
    def __init__(self):
        self.messages = []

    def say(self, message):
        self.messages.append(message)

    def error(self, message):
        self.messages.append(message)


class ManuscriptsStub:
    def __init__(self, languages):
        self._languages = set(languages)

    def presence(self, code):
        return code in self._languages


def test_ordinatio_reads_config_values(tmp_path):
    config = tmp_path / "ordinatio.toml"
    output = tmp_path / "specimina.typ"
    config.write_text(
        "\n".join(
            [
                'ui_lang = "en"',
                'test_langs = ["ru", "en"]',
                f'output = "{output.as_posix()}"',
                "",
            ]
        ),
        encoding="utf-8",
    )
    options = OrdinatioConfig(
        config,
        ManuscriptsStub({"ru", "en"}),
        (),
        ConsoleStub(),
        ExitStub(),
    ).options()
    options.output_file().write("content")
    assert output.exists()


def test_ordinatio_rejects_cli_args(tmp_path):
    config = tmp_path / "ordinatio.toml"
    config.write_text(
        "\n".join(
            [
                'ui_lang = "en"',
                'test_langs = ["en"]',
                'output = "specimina/specimina.typ"',
                "",
            ]
        ),
        encoding="utf-8",
    )
    with pytest.raises(RuntimeError, match="Command-line parameters"):
        OrdinatioConfig(
            config,
            ManuscriptsStub({"en"}),
            ("--ui-lang", "en"),
            ConsoleStub(),
            ExitStub(),
        ).options()


def test_ordinatio_help_exits(tmp_path):
    config = tmp_path / "ordinatio.toml"
    config.write_text(
        "\n".join(
            [
                'ui_lang = "en"',
                'test_langs = ["en"]',
                'output = "specimina/specimina.typ"',
                "",
            ]
        ),
        encoding="utf-8",
    )
    with pytest.raises(SystemExit) as exc:
        OrdinatioConfig(
            config,
            ManuscriptsStub({"en"}),
            ("--help",),
            ConsoleStub(),
            ExitStub(),
        ).options()
    assert exc.value.code == 0
