generate:
	python3 generate_fonts_catalog.py

compile-fonts: generate
	typst compile ./fonts_check.typ

open:
	okular fonts_check.pdf &

clean:
	rm -f fonts_check.pdf fonts_check.typ

.PHONY: generate compile-fonts open clean
