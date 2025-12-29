import re

from src.contracts import FontsConfigContract
from src.io.file_storage import _TomlDocument


class FontsConfig(FontsConfigContract):
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def _load(self):
        data = _TomlDocument(self._path, self._exit).content()
        fonts = self._read_fonts_list("fonts", data.get("fonts", []))
        regexes = self._read_regexes("fonts_re", data.get("fonts_re", []))
        fonts_exclude = self._read_fonts_list(
            "fonts_exclude", data.get("fonts_exclude", [])
        )
        regexes_exclude = self._read_regexes(
            "fonts_re_exclude", data.get("fonts_re_exclude", [])
        )
        return fonts, regexes, fonts_exclude, regexes_exclude

    def _read_fonts_list(self, field, fonts):
        if fonts is None:
            return ()
        if hasattr(fonts, "strip"):
            self._exit.fail(f"{field} must be a list in {self._path}.")
        try:
            items = tuple(fonts)
        except TypeError:
            self._exit.fail(f"{field} must be a list in {self._path}.")
        selected = []
        for font in items:
            try:
                name = font.strip()
            except AttributeError:
                self._exit.fail(f"Invalid {field} entry in {self._path}: {font}")
            if not name:
                self._exit.fail(f"Invalid {field} entry in {self._path}: {font}")
            if name in selected:
                self._exit.fail(f"Duplicate {field} entry in {self._path}: {name}")
            selected.append(name)
        return tuple(selected)

    def _read_regexes(self, field, patterns):
        if patterns is None:
            return ()
        if hasattr(patterns, "strip"):
            self._exit.fail(f"{field} must be a list in {self._path}.")
        try:
            items = tuple(patterns)
        except TypeError:
            self._exit.fail(f"{field} must be a list in {self._path}.")
        compiled = []
        for pattern in items:
            try:
                cleaned = pattern.strip()
            except AttributeError:
                self._exit.fail(f"Invalid {field} regex in {self._path}: {pattern}")
            if not cleaned:
                self._exit.fail(f"Invalid {field} regex in {self._path}: {pattern}")
            try:
                compiled.append(re.compile(cleaned))
            except re.error as exc:
                self._exit.fail(
                    f"Invalid {field} regex in {self._path}: {pattern} ({exc})"
                )
        return tuple(compiled)

    def selection(self, available_fonts):
        fonts, regexes, fonts_exclude, regexes_exclude = self._load()
        if fonts:
            available_set = set(available_fonts)
            missing = [name for name in fonts if name not in available_set]
            if missing:
                self._exit.fail("Fonts not found in Typst: " + ", ".join(missing))
            selected = tuple(fonts)
        elif regexes:
            matched = [
                font
                for font in available_fonts
                if any(regex.search(font) for regex in regexes)
            ]
            if not matched:
                self._exit.fail(f"fonts_re did not match any fonts in {self._path}.")
            selected = tuple(matched)
        else:
            selected = tuple(available_fonts)

        if not fonts_exclude and not regexes_exclude:
            return selected

        exclude_set = set(fonts_exclude)
        filtered = tuple(
            font
            for font in selected
            if font not in exclude_set
            and not any(regex.search(font) for regex in regexes_exclude)
        )
        if selected and not filtered:
            self._exit.fail(f"All fonts excluded by filters in {self._path}.")
        return filtered
