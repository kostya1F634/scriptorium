from src.contracts import FontsContract


class FontsSelection(FontsContract):
    def __init__(self, fonts_source, fonts_filter, console):
        self._fonts = fonts_source
        self._filter = fonts_filter
        self._console = console

    def fonts(self):
        self._console.say("[accent][bold]Collecting Typst fonts...[/bold][/accent]")
        fonts = self._fonts.fonts()
        self._console.say(f"[good]Fonts found:[/good] {len(fonts)}")
        filtered = self._filter.selection(fonts)
        if filtered != fonts:
            self._console.say(f"[warn]Font filter:[/warn] {', '.join(filtered)}")
            self._console.say(f"[good]Fonts for comparison:[/good] {len(filtered)}")
        return filtered
