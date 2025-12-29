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
            self._console.say(self._filter_message(filtered))
            self._console.say(f"[good]Fonts for comparison:[/good] {len(filtered)}")
        return filtered

    def _filter_message(self, filtered):
        total = len(filtered)
        if total == 0:
            return "[warn]Font filter applied:[/warn] 0 selected"
        preview_count = 5
        preview = ", ".join(filtered[:preview_count])
        if total <= preview_count:
            return f"[warn]Font filter applied:[/warn] {total} selected ({preview})"
        return (
            f"[warn]Font filter applied:[/warn] {total} selected "
            f"(e.g., {preview}, ... +{total - preview_count} more)"
        )
