import re

from src.file_storage import TomlFile


class FontsConfig:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler
        self._fonts, self._regexes = self._load()

    def _load(self):
        data = TomlFile(self._path, self._exit).read()
        fonts = self._read_fonts_list(data.get("fonts", []))
        regexes = self._read_regexes(data.get("fonts_re", []))
        return fonts, regexes

    def _read_fonts_list(self, fonts):
        if fonts is None:
            return []
        if not isinstance(fonts, list):
            self._exit.because(
                f"Ошибка: список fonts в {self._path} должен быть массивом."
            )
        selected = []
        for font in fonts:
            if not isinstance(font, str) or not font.strip():
                self._exit.because(
                    f"Ошибка: некорректное имя шрифта в {self._path}: {font}"
                )
            name = font.strip()
            if name in selected:
                self._exit.because(f"Ошибка: шрифт повторяется в {self._path}: {name}")
            selected.append(name)
        return selected

    def _read_regexes(self, patterns):
        if patterns is None:
            return []
        if isinstance(patterns, str):
            patterns = [patterns]
        if not isinstance(patterns, list):
            self._exit.because(
                f"Ошибка: список fonts_re в {self._path} должен быть массивом."
            )
        compiled = []
        for pattern in patterns:
            if not isinstance(pattern, str) or not pattern.strip():
                self._exit.because(
                    f"Ошибка: некорректный regex в {self._path}: {pattern}"
                )
            try:
                compiled.append(re.compile(pattern))
            except re.error as exc:
                self._exit.because(
                    f"Ошибка: невалидный regex в {self._path}: {pattern} ({exc})"
                )
        return compiled

    def names(self):
        return list(self._fonts)

    def select(self, available_fonts):
        if self._fonts:
            available_set = set(available_fonts)
            missing = [name for name in self._fonts if name not in available_set]
            if missing:
                self._exit.because(
                    "Ошибка: шрифты не найдены в системе Typst: " + ", ".join(missing)
                )
            return list(self._fonts)
        if self._regexes:
            matched = [
                font
                for font in available_fonts
                if any(regex.search(font) for regex in self._regexes)
            ]
            if not matched:
                self._exit.because(
                    f"Ошибка: fonts_re не совпал ни с одним шрифтом в {self._path}."
                )
            return matched
        return list(available_fonts)
