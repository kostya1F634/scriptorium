from src.cli_options import Cli, Defaults
from src.console_io import Exit
from src.contracts import AppContract
from src.excerptum_config import ExcerptumConfig
from src.fonts_config import FontsConfig
from src.fonts_selection import FontsSelection
from src.manuscripts_repo import Manuscripts
from src.project_settings import (
    DEFAULT_OUTPUT,
    DEFAULT_TEST_LANGS,
    DEFAULT_UI_LANG,
    EXCERPTUM_CONFIG,
    FONTS_CONFIG,
    MANUSCRIPTS_DIR,
)
from src.specimina_build import SpeciminaBuild
from src.typst_renderer import TypstCompiler, TypstFonts, _FontSamples


class App(AppContract):
    def __init__(self, console):
        self._console = console
        self._exit = Exit(console)

    def run(self):
        excerptum = ExcerptumConfig(EXCERPTUM_CONFIG, self._exit)
        excerptum_names = excerptum.excerptums()
        fonts_filter = FontsConfig(FONTS_CONFIG, self._exit)
        manuscripts = Manuscripts(MANUSCRIPTS_DIR, excerptum_names, self._exit)
        defaults = Defaults(
            DEFAULT_UI_LANG,
            DEFAULT_TEST_LANGS,
            DEFAULT_OUTPUT,
            self._exit,
        )
        defaults.validate(manuscripts)

        options = Cli(manuscripts.languages(), defaults).options()

        filtered_fonts = FontsSelection(
            TypstFonts(self._exit),
            fonts_filter,
            self._console,
        ).fonts()
        options.report(self._console, excerptum_names)

        ui_pack = options.ui_pack(manuscripts)
        sample_languages = options.sample_languages(manuscripts)
        samples = _FontSamples(sample_languages, excerptum_names, ui_pack)
        catalog = ui_pack.catalog(filtered_fonts, samples)

        output = options.output_file()
        SpeciminaBuild(
            catalog,
            output,
            TypstCompiler(self._exit),
            self._console,
        ).run()
        self._console.say("\n[accent]Open the PDF:[/accent] [bold]make open[/bold]")
