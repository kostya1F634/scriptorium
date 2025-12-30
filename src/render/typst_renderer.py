import subprocess
from datetime import datetime

from src.contracts import CatalogContract, CompilerContract, FontsContract


class TypstFonts(FontsContract):
    def __init__(self, exit_handler):
        self._exit = exit_handler

    def fonts(self):
        try:
            result = subprocess.run(
                ["typst", "fonts"], capture_output=True, text=True, check=True
            )
            return tuple(
                line.strip()
                for line in result.stdout.strip().split("\n")
                if line.strip()
            )
        except subprocess.CalledProcessError as exc:
            self._exit.fail(f"Failed to get font list: {exc}")
        except FileNotFoundError:
            self._exit.fail("Typst not found. Install Typst.")


class TypstCompiler(CompilerContract):
    def __init__(self, exit_handler):
        self._exit = exit_handler

    def compile(self, input_path, output_path):
        try:
            subprocess.run(
                ["typst", "compile", str(input_path), str(output_path)],
                capture_output=True,
                text=True,
                check=True,
            )
        except subprocess.CalledProcessError as exc:
            details = exc.stderr.strip() or exc.stdout.strip()
            message = f"Typst compilation failed: {exc}"
            if details:
                message = f"{message}\n{details}"
            self._exit.fail(message)


class _FontSamples:
    def __init__(self, languages, excerptum_names, ui_pack):
        self._languages = tuple(languages)
        self._excerptum_names = tuple(excerptum_names)
        self._ui_pack = ui_pack

    def typst(self):
        sections = []
        for index, excerptum_name in enumerate(self._excerptum_names):
            sections.extend(self._render_excerptum(excerptum_name))
            if index < len(self._excerptum_names) - 1:
                next_name = self._excerptum_names[index + 1]
                sections.append(self._divider_label(next_name))

        function_body = "\n".join(sections)

        return f"""// Функция для отображения образца шрифта
#let font-sample(label, font-name) = {{
  block(
    width: 100%,
    fill: rgb(\"#eef2f7\"),
    inset: 12pt,
    radius: 5pt,
    breakable: false,
  )[
    #text(size: 15pt, weight: \"bold\", fill: rgb(\"#2c3e50\"))[#label]

    #set text(font: font-name)

    #v(0.4em)
{function_body}
  ]
  v(0.8em)
}}
"""

    def _render_excerptum(self, name):
        if name == "base":
            return self._base_section()
        if name == "styles":
            return self._styles_section()
        if name == "sizes":
            return self._sizes_section()
        if name in ("legibility", "tracking"):
            return self._bilingual_section(name, 10)
        if name == "practical":
            return self._text_section(name, 10, divider=True)
        if name == "kerning":
            return self._text_section(name, 10)
        if name == "symbols":
            return self._symbols_section()
        return []

    def _divider_label(self, name):
        label = self._ui_pack.excerptum(name).label()
        return f"""
    #v(0.3em)
    #table(
      columns: (1fr, auto, 1fr),
      align: center + horizon,
      stroke: 0pt,
      [#line(length: 100%, stroke: 0.5pt + rgb("#ddd"))],
      [#pad(x: 0.6em)[#text(size: 8pt, fill: rgb("#999"))[{label}]]],
      [#line(length: 100%, stroke: 0.5pt + rgb("#ddd"))],
    )
    #v(0.3em)"""

    def _base_section(self):
        label = self._ui_pack.excerptum("base").label()
        pangrams = [lang.excerptum("base").value("pangram") for lang in self._languages]
        if not pangrams:
            return []
        joined = "\n      #linebreak()\n      ".join(pangrams)
        return [
            f"""
    // {label}
    #text(size: 11pt)[
      {joined}
    ]"""
        ]

    def _styles_section(self):
        label = self._ui_pack.excerptum("styles").label()
        rows = []
        for lang in self._languages:
            sample = lang.excerptum("styles")
            rows.append(
                f"[*{sample.value('bold')}*], [_{sample.value('italic')}_], [*_{sample.value('bold_italic')}_*], [#underline[{sample.value('underlined')}]], [#strike[{sample.value('strikethrough')}]]"
            )
        body = ",\n      ".join(rows)
        return [
            f"""
    // {label}
    #table(
      columns: (1fr, 1fr, 1fr, 1fr, 1fr),
      align: center + horizon,
      stroke: 0.25pt,
      {body}
    )"""
        ]

    def _sizes_section(self):
        label = self._ui_pack.excerptum("sizes").label()
        rows = []
        for lang in self._languages:
            sample = lang.excerptum("sizes")
            rows.append(
                f"[#text(size: 8pt)[{sample.value('small')} (8pt)]], [{sample.value('normal')} (10pt)], [#text(size: 12pt)[{sample.value('large')} (12pt)]], [#text(size: 14pt)[{sample.value('heading')} (14pt)]]"
            )
        body = ",\n      ".join(rows)
        return [
            f"""
    // {label}
    #table(
      columns: (1fr, 1fr, 1fr, 1fr),
      align: center + horizon,
      stroke: 0.25pt,
      {body}
    )"""
        ]

    def _text_section(self, name, size, divider=False):
        sections = [f"\n    // {self._ui_pack.excerptum(name).label()}"]
        for index, lang in enumerate(self._languages):
            sections.append(
                f"""
    #text(size: {size}pt)[
      {lang.excerptum(name).value("text")}
    ]"""
            )
            if divider and index < len(self._languages) - 1:
                sections.append(
                    """
    #linebreak()
    #line(length: 100%, stroke: (paint: rgb("#cfcfcf"), thickness: 0.5pt, dash: (2pt, 2pt)))
    #linebreak()"""
                )
        return sections

    def _bilingual_section(self, name, size):
        label = self._ui_pack.excerptum(name).label()
        columns = []
        for lang in self._languages:
            columns.append(
                f"""
      [#text(size: {size}pt)[{lang.excerptum(name).value("text")}]]"""
            )
        if not columns:
            return []
        body = ",".join(columns)
        return [
            f"""
    // {label}
    #table(
      columns: ({", ".join(["1fr"] * len(columns))}),
      align: top + left,
      stroke: 0pt,{body}
    )"""
        ]

    def _symbols_section(self):
        return [
            f"""
    // {self._ui_pack.excerptum("symbols").label()}
    #text(size: 9pt)[
      {self._ui_pack.excerptum("symbols").value("text")}
    ]"""
        ]


class _FontBlocks:
    def __init__(self, fonts):
        self._fonts = tuple(fonts)

    def typst(self):
        lines = []
        for index, font in enumerate(self._fonts, start=1):
            label = f"{index} {font}"
            lines.append(f'== {label}\n#font-sample("{label}", "{font}")\n')
        return "\n".join(lines)


class TypstCatalog(CatalogContract):
    def __init__(self, fonts, ui_text, samples, ui_lang):
        self._fonts = tuple(fonts)
        self._ui = ui_text
        self._samples = samples
        self._ui_lang = ui_lang

    def typst(self):
        header = f'''#set page(margin: 1.0cm, numbering: "1", width: 297mm, height: 430mm)
#set text(size: 10pt, lang: "{self._ui_lang}")

// Скрываем заголовки шрифтов, оставляя их для оглавления
#show heading.where(level: 2): _ => []

{self._ui.cover(len(self._fonts), datetime.now().strftime("%d.%m.%Y %H:%M"))}
{self._ui.outline()}
{self._samples.typst()}
{self._ui.samples_title()}
'''

        return header + _FontBlocks(self._fonts).typst()
