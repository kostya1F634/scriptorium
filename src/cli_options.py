import argparse

from src.contracts import DefaultsContract, OptionsContract, OptionsSourceContract


class Defaults(DefaultsContract):
    def __init__(self, ui_lang, test_langs, output, exit_handler):
        self._ui_lang = ui_lang
        self._test_langs = tuple(test_langs)
        self._output = output
        self._exit = exit_handler

    def apply(self, parser, available_langs):
        parser.add_argument(
            "--ui-lang",
            choices=available_langs,
            default=self._ui_lang,
            help="Catalog UI language (titles, descriptions). Default: en",
        )

        parser.add_argument(
            "--test-langs",
            nargs="+",
            choices=available_langs,
            default=self._test_langs,
            help="Languages for sample excerpts. Use one or more. Default: ru en",
        )

        parser.add_argument(
            "-o",
            "--output",
            default=self._output,
            help="Output file path. Default: specimina/specimina.typ",
        )

    def validate(self, manuscripts):
        if not manuscripts.presence(self._ui_lang):
            self._exit.fail(f"Default UI language not found: {self._ui_lang}")
        missing = [lang for lang in self._test_langs if not manuscripts.presence(lang)]
        if missing:
            self._exit.fail(f"Default sample languages not found: {', '.join(missing)}")


class Options(OptionsContract):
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


class Cli(OptionsSourceContract):
    def __init__(self, available_langs, defaults):
        self._available_langs = available_langs
        self._defaults = defaults

    def options(self):
        parser = argparse.ArgumentParser(
            description="Typst font catalog generator",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s                           # Default: en UI, ru+en samples
  %(prog)s --ui-lang en              # English UI, samples in both languages
  %(prog)s --test-langs ru           # Russian-only samples
  %(prog)s --test-langs en           # English-only samples
  %(prog)s --test-langs ru en        # Samples in both languages (default)
  %(prog)s --ui-lang en --test-langs en  # Fully English catalog
        """,
        )

        self._defaults.apply(parser, self._available_langs)

        args = parser.parse_args()
        return Options(args.ui_lang, args.test_langs, args.output)
