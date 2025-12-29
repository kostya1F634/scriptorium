from src.app import app_runner


class ConsoleStub:
    def __init__(self):
        self.messages = []

    def say(self, message):
        self.messages.append(message)

    def error(self, message):
        self.messages.append(message)


class ExcerptumStub:
    def __init__(self, _path, _exit_handler):
        pass

    def excerptums(self):
        return ("base",)


class FontsConfigStub:
    def __init__(self, _path, _exit_handler):
        pass


class ManuscriptsStub:
    def __init__(self, _path, _excerptum_names, _exit_handler):
        pass


class UiPackStub:
    def __init__(self):
        self.catalog_args = None

    def catalog(self, fonts, samples):
        self.catalog_args = (fonts, samples)
        return CatalogStub()


class OptionsStub:
    def __init__(self, ui_pack, sample_languages, output):
        self._ui_pack = ui_pack
        self._sample_languages = sample_languages
        self._output = output
        self.reported = False

    def report(self, _console, _excerptum_names):
        self.reported = True

    def ui_pack(self, _manuscripts):
        return self._ui_pack

    def sample_languages(self, _manuscripts):
        return self._sample_languages

    def output_file(self):
        return self._output


class OrdinatioConfigStub:
    def __init__(self, _path, _manuscripts, args, _console, _exit_handler):
        self._args = tuple(args)

    def options(self):
        return OptionsStub(UiPackStub(), ("lang",), OutputStub())


class FontsSelectionStub:
    def __init__(self, _fonts_source, _fonts_filter, _console):
        pass

    def fonts(self):
        return ("Font A",)


class TypstFontsStub:
    def __init__(self, _exit_handler):
        pass


class TypstCompilerStub:
    def __init__(self, _exit_handler):
        pass


class FontSamplesStub:
    def __init__(self, _languages, _excerptum_names, _ui_pack):
        pass


class CatalogStub:
    def typst(self):
        return "content"


class OutputStub:
    def __init__(self):
        self.used = False

    def write(self, _content):
        self.used = True
        return self

    def compile(self, _compiler):
        return self

    def report(self, _console, _content):
        return self


class SpeciminaBuildStub:
    def __init__(self, _catalog, _output, _compiler, _console):
        pass

    def run(self):
        pass


def test_app_runner_executes_pipeline(monkeypatch):
    monkeypatch.setattr(app_runner, "ExcerptumConfig", ExcerptumStub)
    monkeypatch.setattr(app_runner, "FontsConfig", FontsConfigStub)
    monkeypatch.setattr(app_runner, "Manuscripts", ManuscriptsStub)
    monkeypatch.setattr(app_runner, "OrdinatioConfig", OrdinatioConfigStub)
    monkeypatch.setattr(app_runner, "FontsSelection", FontsSelectionStub)
    monkeypatch.setattr(app_runner, "TypstFonts", TypstFontsStub)
    monkeypatch.setattr(app_runner, "TypstCompiler", TypstCompilerStub)
    monkeypatch.setattr(app_runner, "_FontSamples", FontSamplesStub)
    monkeypatch.setattr(app_runner, "SpeciminaBuild", SpeciminaBuildStub)
    console = ConsoleStub()
    app_runner.App(console, ("--ignored",)).run()
    assert any("Open the PDF" in message for message in console.messages)
