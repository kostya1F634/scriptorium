import argparse


class Defaults:
    def __init__(self, ui_lang, test_langs, output, exit_handler):
        self._ui_lang = ui_lang
        self._test_langs = list(test_langs)
        self._output = output
        self._exit = exit_handler

    def ui_lang(self):
        return self._ui_lang

    def test_langs(self):
        return list(self._test_langs)

    def output(self):
        return self._output

    def validate(self, manuscripts):
        if not manuscripts.has(self._ui_lang):
            self._exit.because(
                f"Ошибка: язык интерфейса по умолчанию отсутствует: {self._ui_lang}"
            )
        missing = [lang for lang in self._test_langs if not manuscripts.has(lang)]
        if missing:
            self._exit.because(
                f"Ошибка: отсутствуют языки по умолчанию: {', '.join(missing)}"
            )


class Options:
    def __init__(self, ui_lang, test_langs, output):
        self._ui_lang = ui_lang
        self._test_langs = list(test_langs)
        self._output = output

    def ui_lang(self):
        return self._ui_lang

    def test_langs(self):
        return list(self._test_langs)

    def output(self):
        return self._output


class Cli:
    def __init__(self, available_langs, defaults):
        self._available_langs = available_langs
        self._defaults = defaults

    def read(self):
        parser = argparse.ArgumentParser(
            description="Генератор каталога шрифтов Typst",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Примеры использования:
  %(prog)s                           # По умолчанию: русский UI, тесты на русском и английском
  %(prog)s --ui-lang en              # Английский интерфейс, тесты на обоих языках
  %(prog)s --test-langs ru           # Только русские тесты
  %(prog)s --test-langs en           # Только английские тесты
  %(prog)s --test-langs ru en        # Тесты на обоих языках (по умолчанию)
  %(prog)s --ui-lang en --test-langs en  # Полностью английский каталог
        """,
        )

        parser.add_argument(
            "--ui-lang",
            choices=self._available_langs,
            default=self._defaults.ui_lang(),
            help="Язык интерфейса каталога (заголовки, описания). По умолчанию: ru",
        )

        parser.add_argument(
            "--test-langs",
            nargs="+",
            choices=self._available_langs,
            default=self._defaults.test_langs(),
            help="Языки для тестовых образцов. Можно указать несколько. По умолчанию: ru en",
        )

        parser.add_argument(
            "-o",
            "--output",
            default=self._defaults.output(),
            help="Имя выходного файла. По умолчанию: specimina/specimina.typ",
        )

        args = parser.parse_args()
        return Options(args.ui_lang, args.test_langs, args.output)
