from src.config.excerptum_config import ExcerptumConfig
from src.config.fonts_config import FontsConfig
from src.config.ordinatio_config import OrdinatioConfig
from src.config.project_settings import (
    EXCERPTUM_CONFIG,
    FONTS_CONFIG,
    MANUSCRIPTS_DIR,
    ORDINATIO_CONFIG,
)
from src.contracts import AppContract
from src.io.console_io import Exit
from src.manuscripts.manuscripts_repo import Manuscripts
from src.pipeline.fonts_selection import FontsSelection
from src.pipeline.specimina_build import SpeciminaBuild
from src.render.typst_renderer import TypstCompiler, TypstFonts, _FontSamples


class App(AppContract):
    def __init__(self, console, args):
        self._console = console
        self._args = tuple(args)
        self._exit = Exit(console)

    def run(self):
        excerptum = ExcerptumConfig(EXCERPTUM_CONFIG, self._exit)
        excerptum_names = excerptum.excerptums()
        fonts_filter = FontsConfig(FONTS_CONFIG, self._exit)
        manuscripts = Manuscripts(MANUSCRIPTS_DIR, excerptum_names, self._exit)
        options = OrdinatioConfig(
            ORDINATIO_CONFIG,
            manuscripts,
            self._args,
            self._console,
            self._exit,
        ).options()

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
