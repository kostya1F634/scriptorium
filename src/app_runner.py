from src.cli_options import Cli, Defaults
from src.console_io import Exit
from src.excerptum_config import ExcerptumConfig
from src.file_storage import OutputFile
from src.fonts_config import FontsConfig
from src.manuscripts_repo import Manuscripts
from src.project_settings import (
    DEFAULT_OUTPUT,
    DEFAULT_TEST_LANGS,
    DEFAULT_UI_LANG,
    EXCERPTUM_CONFIG,
    FONTS_CONFIG,
    MANUSCRIPTS_DIR,
)
from src.typst_renderer import FontSamples, TypstCatalog, TypstCompiler, TypstFonts


class App:
    def __init__(self, console):
        self._console = console
        self._exit = Exit(console)

    def run(self):
        excerptum = ExcerptumConfig(EXCERPTUM_CONFIG, self._exit)
        excerptum_names = excerptum.names()
        fonts_filter = FontsConfig(FONTS_CONFIG, self._exit)
        manuscripts = Manuscripts(MANUSCRIPTS_DIR, excerptum_names, self._exit)
        defaults = Defaults(
            DEFAULT_UI_LANG,
            DEFAULT_TEST_LANGS,
            DEFAULT_OUTPUT,
            self._exit,
        )
        defaults.validate(manuscripts)

        options = Cli(manuscripts.languages(), defaults).read()

        self._console.say("Получение списка шрифтов Typst...")
        fonts = TypstFonts(self._exit).values()
        self._console.say(f"Найдено шрифтов: {len(fonts)}")
        filtered_fonts = fonts_filter.select(fonts)
        if filtered_fonts != fonts:
            self._console.say(f"Фильтр шрифтов: {', '.join(filtered_fonts)}")
            self._console.say(f"Шрифтов для сравнения: {len(filtered_fonts)}")
        self._console.say(f"Язык интерфейса: {options.ui_lang()}")
        self._console.say(f"Языки тестов: {', '.join(options.test_langs())}")
        self._console.say(f"Excerptum образцов: {', '.join(excerptum_names)}")

        self._console.say("Генерация каталога...")
        ui_pack = manuscripts.pack(options.ui_lang())
        sample_languages = manuscripts.select(options.test_langs())
        samples = FontSamples(sample_languages, excerptum_names, ui_pack.samples())
        catalog = TypstCatalog(
            filtered_fonts,
            ui_pack.ui(),
            samples,
            options.ui_lang(),
        )

        output = OutputFile(options.output())
        content = catalog.render()
        output.write(content)

        self._console.say("Компиляция Typst...")
        TypstCompiler(self._exit).compile(output.path(), output.pdf_path())

        self._console.say(f"✓ Каталог создан: {output.path()}")
        self._console.say(f"  Путь: {output.path().resolve()}")
        self._console.say(f"✓ PDF создан: {output.pdf_path()}")
        self._console.say(f"  Путь: {output.pdf_path().resolve()}")
        self._console.say(f"  Строк: {len(content.splitlines())}")
        self._console.say(f"  Размер: {len(content)} байт")
        self._console.say("\nОткройте PDF: make open")
