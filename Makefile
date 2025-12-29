compile:
	uv run scriptorium.py

open:
	./scripts/open-pdf specimina/specimina.pdf

help:
	uv run scriptorium.py --help

clean:
	rm -f specimina/specimina.pdf specimina/specimina.typ

.PHONY: compile open help clean
