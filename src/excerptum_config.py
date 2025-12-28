from src.file_storage import TomlFile
from src.project_settings import REQUIRED_EXCERPTUM_FIELDS


class ExcerptumConfig:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler
        self._excerptums = self._load()

    def _load(self):
        data = TomlFile(self._path, self._exit).read()
        excerptums = data.get("excerptum")
        if not isinstance(excerptums, list) or not excerptums:
            self._exit.because(
                f"Ошибка: в {self._path} ожидается непустой список excerptum."
            )
        selected = []
        for excerptum in excerptums:
            if not isinstance(excerptum, str) or not excerptum.strip():
                self._exit.because(
                    f"Ошибка: некорректное имя excerptum в {self._path}: {excerptum}"
                )
            name = excerptum.strip()
            if name in selected:
                self._exit.because(
                    f"Ошибка: excerptum образцов повторяется в {self._path}: {name}"
                )
            if name not in REQUIRED_EXCERPTUM_FIELDS:
                self._exit.because(f"Ошибка: неизвестная excerptum образцов: {name}")
            selected.append(name)
        return selected

    def names(self):
        return list(self._excerptums)
