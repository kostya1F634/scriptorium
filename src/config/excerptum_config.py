from src.config.project_settings import REQUIRED_EXCERPTUM_FIELDS
from src.contracts import ExcerptumConfigContract
from src.io.file_storage import _TomlDocument


class ExcerptumConfig(ExcerptumConfigContract):
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def _load(self):
        data = _TomlDocument(self._path, self._exit).content()
        excerptums = data.get("excerptum")
        if hasattr(excerptums, "strip"):
            self._exit.fail(f"Expected an excerptum list in {self._path}.")
        try:
            items = tuple(excerptums)
        except TypeError:
            self._exit.fail(f"Expected an excerptum list in {self._path}.")
        if not items:
            self._exit.fail(f"Expected a non-empty excerptum list in {self._path}.")
        selected = []
        for excerptum in items:
            try:
                name = excerptum.strip()
            except AttributeError:
                self._exit.fail(f"Invalid excerptum name in {self._path}: {excerptum}")
            if not name:
                self._exit.fail(f"Invalid excerptum name in {self._path}: {excerptum}")
            if name in selected:
                self._exit.fail(f"Duplicate excerptum name in {self._path}: {name}")
            if name not in REQUIRED_EXCERPTUM_FIELDS:
                self._exit.fail(f"Unknown excerptum name: {name}")
            selected.append(name)
        return selected

    def excerptums(self):
        return tuple(self._load())
