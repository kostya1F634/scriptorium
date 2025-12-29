#!/usr/bin/env python3
"""CLI entrypoint."""

import sys

from src.app.app_runner import App
from src.io.console_io import Console


def main():
    App(Console(sys.stdout, sys.stderr), sys.argv[1:]).run()


if __name__ == "__main__":
    main()
