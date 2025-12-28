import json
from pathlib import Path


class JsonFile:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def read(self):
        try:
            return json.loads(self._path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            self._exit.because(f"Ошибка: файл не найден: {self._path}")
        except json.JSONDecodeError as exc:
            self._exit.because(f"Ошибка: не удалось разобрать JSON {self._path}: {exc}")


class OutputFile:
    def __init__(self, path):
        self._path = Path(path)

    def write(self, content):
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(content, encoding="utf-8")

    def path(self):
        return self._path

    def pdf_path(self):
        return self._path.with_suffix(".pdf")
