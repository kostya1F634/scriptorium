compile:
	uv run scriptorium.py

open:
	./scripts/open-pdf specimina/specimina.pdf

help:
	uv run scriptorium.py --help

test:
	uv run pytest

coverage:
	uv run pytest --cov=src --cov-report=term-missing

clean:
	rm -f specimina/specimina.pdf specimina/specimina.typ

.PHONY: compile open help test coverage clean
