from rich.console import Console as RichConsole
from rich.theme import Theme

from src.contracts import ConsoleContract, ExitContract


class Console(ConsoleContract):
    def __init__(self, out, err):
        theme = Theme(
            {
                "accent": "cyan",
                "good": "green",
                "warn": "yellow",
                "bad": "red",
                "muted": "dim",
            }
        )
        self._out = RichConsole(file=out, theme=theme, highlight=False)
        self._err = RichConsole(file=err, theme=theme, highlight=False)

    def say(self, message):
        self._out.print(message)

    def error(self, message):
        self._err.print(f"[bad][bold]Error:[/bold][/bad] {message}")


class Exit(ExitContract):
    def __init__(self, console):
        self._console = console

    def fail(self, message):
        self._console.error(message)
        raise SystemExit(1)
