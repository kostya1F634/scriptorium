generate:
	uv run python scriptorium.py

compile-fonts: generate

open:
	okular specimina/specimina.pdf &

clean:
	rm -f specimina/specimina.pdf specimina/specimina.typ

.PHONY: generate compile-fonts open clean
