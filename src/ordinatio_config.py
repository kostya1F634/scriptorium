from src.contracts import OptionsContract, OptionsSourceContract
from src.file_storage import _TomlDocument


class OrdinatioOptions(OptionsContract):
    def __init__(self, ui_lang, test_langs, output):
        self._ui_lang = ui_lang
        self._test_langs = tuple(test_langs)
        self._output = output

    def ui_pack(self, manuscripts):
        return manuscripts.pack(self._ui_lang)

    def sample_languages(self, manuscripts):
        return manuscripts.selection(self._test_langs)

    def output_file(self):
        from src.file_storage import OutputFile

        return OutputFile(self._output)

    def report(self, console, excerptum_names):
        console.say(f"[accent]UI language:[/accent] {self._ui_lang}")
        console.say(f"[accent]Sample languages:[/accent] {', '.join(self._test_langs)}")
        console.say(
            f"[accent]Excerptum sections:[/accent] {', '.join(excerptum_names)}"
        )


class OrdinatioConfig(OptionsSourceContract):
    def __init__(self, path, manuscripts, args, console, exit_handler):
        self._path = path
        self._manuscripts = manuscripts
        self._args = tuple(args)
        self._console = console
        self._exit = exit_handler

    def options(self):
        if self._help_requested():
            self._help()
            raise SystemExit(0)
        if self._args:
            self._exit.fail(
                "Command-line parameters are not supported. Edit configuratio/ordinatio.toml."
            )
        data = _TomlDocument(self._path, self._exit).content()
        ui_lang = self._string(data.get("ui_lang"), "ui_lang")
        test_langs = self._list(data.get("test_langs"), "test_langs")
        output = self._string(data.get("output"), "output")
        self._validate_languages(ui_lang, test_langs)
        return OrdinatioOptions(ui_lang, test_langs, output)

    def _help_requested(self):
        if not self._args:
            return False
        return self._args in (("-h",), ("--help",))

    def _help(self):
        self._console.say("[accent][bold]Usage[/bold][/accent]")
        self._console.say("  uv run scriptorium.py")
        self._console.say("  uv run scriptorium.py --help")
        self._console.say("")
        self._console.say("[accent][bold]Configuration[/bold][/accent]")
        self._console.say(f"  {self._path}")
        self._console.say('  ui_lang = "en"')
        self._console.say('  test_langs = ["ru", "en"]')
        self._console.say('  output = "specimina/specimina.typ"')
        self._console.say("")
        self._console.say("[muted]Command-line parameters are not supported.[/muted]")

    def _string(self, value, field):
        if value is None:
            self._exit.fail(f"Missing {field} in {self._path}.")
        try:
            text = value.strip()
        except AttributeError:
            self._exit.fail(f"{field} must be a string in {self._path}.")
        if not text:
            self._exit.fail(f"{field} must be a non-empty string in {self._path}.")
        return text

    def _list(self, value, field):
        if value is None:
            self._exit.fail(f"Missing {field} in {self._path}.")
        if hasattr(value, "strip"):
            self._exit.fail(f"{field} must be a list in {self._path}.")
        try:
            items = tuple(value)
        except TypeError:
            self._exit.fail(f"{field} must be a list in {self._path}.")
        if not items:
            self._exit.fail(f"{field} must not be empty in {self._path}.")
        selected = []
        for item in items:
            try:
                name = item.strip()
            except AttributeError:
                self._exit.fail(f"Invalid {field} entry in {self._path}: {item}")
            if not name:
                self._exit.fail(f"Invalid {field} entry in {self._path}: {item}")
            if name in selected:
                self._exit.fail(f"Duplicate {field} entry in {self._path}: {name}")
            selected.append(name)
        return tuple(selected)

    def _validate_languages(self, ui_lang, test_langs):
        if not self._manuscripts.presence(ui_lang):
            self._exit.fail(f"UI language not found: {ui_lang}")
        missing = [lang for lang in test_langs if not self._manuscripts.presence(lang)]
        if missing:
            self._exit.fail("Sample languages not found: " + ", ".join(missing))
