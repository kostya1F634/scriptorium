import ast
import json
import re
from pathlib import Path

try:
    import tomllib as _toml_loader
except ModuleNotFoundError:
    _toml_loader = None

try:
    import tomli as _toml_fallback
except ModuleNotFoundError:
    _toml_fallback = None


class TomlFile:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def read(self):
        try:
            text = self._path.read_text(encoding="utf-8")
        except FileNotFoundError:
            self._exit.because(f"Ошибка: файл не найден: {self._path}")
        loader = _toml_loader or _toml_fallback
        if loader:
            try:
                return loader.loads(text)
            except Exception as exc:
                self._exit.because(
                    f"Ошибка: не удалось разобрать TOML {self._path}: {exc}"
                )
        return SimpleToml(text, self._exit, self._path).read()


class SimpleToml:
    def __init__(self, text, exit_handler, path):
        self._text = text
        self._exit = exit_handler
        self._path = path

    def read(self):
        payload = self._strip_comments(self._text)
        matches = list(
            re.finditer(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\[(.*?)]", payload)
        )
        if not matches:
            self._exit.because(f"Ошибка: в {self._path} не найден ни один список.")
        result = {}
        for match in matches:
            key = match.group(1)
            list_text = f"[{match.group(2)}]"
            try:
                result[key] = ast.literal_eval(list_text)
            except (SyntaxError, ValueError) as exc:
                self._exit.because(
                    f"Ошибка: не удалось разобрать {key} в {self._path}: {exc}"
                )
        return result

    def _strip_comments(self, text):
        lines = []
        for line in text.splitlines():
            chunk = line.split("#", 1)[0].strip()
            if chunk:
                lines.append(chunk)
        return " ".join(lines)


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
