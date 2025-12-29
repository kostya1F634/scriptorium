import ast
import json
import re
from pathlib import Path

from src.contracts import OutputContract

try:
    import tomllib as _toml_loader
except ModuleNotFoundError:
    _toml_loader = None

try:
    import tomli as _toml_fallback
except ModuleNotFoundError:
    _toml_fallback = None


class _TomlDocument:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def content(self):
        try:
            text = self._path.read_text(encoding="utf-8")
        except FileNotFoundError:
            self._exit.fail(f"File not found: {self._path}")
        loader = _toml_loader or _toml_fallback
        if loader:
            try:
                return loader.loads(text)
            except Exception as exc:
                self._exit.fail(f"Failed to parse TOML {self._path}: {exc}")
        return _TomlLists(text, self._exit, self._path).content()


class _TomlLists:
    def __init__(self, text, exit_handler, path):
        self._text = text
        self._exit = exit_handler
        self._path = path

    def content(self):
        payload = self._strip_comments(self._text)
        matches = list(
            re.finditer(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\[(.*?)]", payload)
        )
        if not matches:
            self._exit.fail(f"No lists found in {self._path}.")
        result = {}
        for match in matches:
            key = match.group(1)
            list_text = f"[{match.group(2)}]"
            try:
                result[key] = ast.literal_eval(list_text)
            except (SyntaxError, ValueError) as exc:
                self._exit.fail(f"Failed to parse {key} in {self._path}: {exc}")
        return result

    def _strip_comments(self, text):
        lines = []
        for line in text.splitlines():
            chunk = line.split("#", 1)[0].strip()
            if chunk:
                lines.append(chunk)
        return " ".join(lines)


class _JsonDocument:
    def __init__(self, path, exit_handler):
        self._path = path
        self._exit = exit_handler

    def content(self):
        try:
            return json.loads(self._path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            self._exit.fail(f"File not found: {self._path}")
        except json.JSONDecodeError as exc:
            self._exit.fail(f"Failed to parse JSON {self._path}: {exc}")


class OutputFile(OutputContract):
    def __init__(self, path):
        self._path = Path(path)

    def write(self, content):
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(content, encoding="utf-8")
        return self

    def compile(self, compiler):
        compiler.compile(self._path, self._path.with_suffix(".pdf"))
        return self

    def report(self, console, content):
        pdf_path = self._path.with_suffix(".pdf")
        console.say(f"[good][bold]Catalog generated:[/bold][/good] {self._path}")
        console.say(f"[muted]Path:[/muted] {self._path.resolve()}")
        console.say(f"[good][bold]PDF generated:[/bold][/good] {pdf_path}")
        console.say(f"[muted]Path:[/muted] {pdf_path.resolve()}")
        console.say(f"[muted]Lines:[/muted] {len(content.splitlines())}")
        console.say(f"[muted]Size:[/muted] {self._size_label(len(content))}")
        return self

    def _size_label(self, size_bytes):
        if size_bytes >= 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        if size_bytes >= 1024:
            return f"{size_bytes / 1024:.1f} KB"
        return f"{size_bytes} bytes"
