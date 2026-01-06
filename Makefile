.DEFAULT_GOAL := help

sync: ## Install dependencies via uv sync
	uv sync

compile: ## Generate and compile the catalog
	uv run scriptorium.py

open: ## Open the PDF in the default viewer
	./scripts/open-pdf specimina/specimina.pdf

help: ## Show available Makefile commands
	@awk 'BEGIN {FS = ":.*##"} /^[a-zA-Z0-9_.-]+:.*##/ {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

test: ## Run unit tests
	uv run pytest

coverage: ## Run unit tests with coverage
	uv run pytest --cov=src --cov-report=term-missing

clean: ## Remove generated files
	rm -f specimina/specimina.pdf specimina/specimina.typ

.PHONY: sync compile open help test coverage clean
