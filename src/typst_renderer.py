import subprocess
from datetime import datetime


class TypstFonts:
    def __init__(self, exit_handler):
        self._exit = exit_handler

    def values(self):
        try:
            result = subprocess.run(
                ["typst", "fonts"], capture_output=True, text=True, check=True
            )
            return [
                line.strip()
                for line in result.stdout.strip().split("\n")
                if line.strip()
            ]
        except subprocess.CalledProcessError as exc:
            self._exit.because(f"Ошибка при получении списка шрифтов: {exc}")
        except FileNotFoundError:
            self._exit.because("Ошибка: typst не найден. Установите Typst.")


class TypstCompiler:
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
            message = f"Ошибка компиляции Typst: {exc}"
            if details:
                message = f"{message}\n{details}"
            self._exit.because(message)


class FontSamples:
    def __init__(self, languages, excerptum_names, ui_samples):
        self._languages = languages
        self._excerptum_names = list(excerptum_names)
        self._ui_samples = ui_samples

    def render(self):
        sections = []
        for index, excerptum_name in enumerate(self._excerptum_names):
            sections.extend(self._render_excerptum(excerptum_name))
            if index < len(self._excerptum_names) - 1:
                sections.append(self._divider())

        function_body = "\n".join(sections)

        return f"""// Функция для отображения образца шрифта
#let font-sample(label, font-name) = {{
  block(
    width: 100%,
    fill: rgb(\"#f8f8f8\"),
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
        if name == "practical":
            return self._practical_section()
        if name == "symbols":
            return self._symbols_section()
        return []

    def _divider(self):
        return """
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)"""

    def _base_section(self):
        label = self._ui_samples.excerptum("base").label()
        pangrams = [
            lang.samples().excerptum("base").value("pangram")
            for lang in self._languages
        ]
        if not pangrams:
            return []
        return [
            f"""
    // {label}
    #text(size: 11pt)[
      {" ".join(pangrams)}
    ]"""
        ]

    def _styles_section(self):
        sections = []
        for index, lang in enumerate(self._languages):
            sample = lang.samples().excerptum("styles")
            label = sample.label()
            if index != 0:
                label = f"{label} ({lang.code().upper()})"
            sections.append(
                f"""
    // {label}
    #text(size: 10pt)[
      *{sample.value("bold")}* | _{sample.value("italic")}_ | *_{sample.value("bold_italic")}_* | #underline[{sample.value("underlined")}] | #strike[{sample.value("strikethrough")}]
    ]"""
            )
        return sections

    def _sizes_section(self):
        sections = []
        for index, lang in enumerate(self._languages):
            sample = lang.samples().excerptum("sizes")
            label = sample.label()
            if index != 0:
                label = f"{label} ({lang.code().upper()})"
            sections.append(
                f"""
    // {label}
    #text(size: 8pt)[{sample.value("small")} (8pt)] |
    {sample.value("normal")} (10pt) |
    #text(size: 12pt)[{sample.value("large")} (12pt)] |
    #text(size: 14pt)[{sample.value("heading")} (14pt)]"""
            )
        return sections

    def _practical_section(self):
        sections = [
            f"""
    // {self._ui_samples.excerptum("practical").label()}
    #text(size: 10pt)["""
        ]
        for lang in self._languages:
            sections.append(
                f"""
      {lang.samples().excerptum("practical").value("text")}"""
            )
        sections.append(
            """
    ]"""
        )
        return sections

    def _symbols_section(self):
        return [
            f"""
    // {self._ui_samples.excerptum("symbols").label()}
    #text(size: 9pt)[
      {self._ui_samples.excerptum("symbols").value("text")}
    ]"""
        ]


class FontBlocks:
    def __init__(self, fonts):
        self._fonts = fonts

    def render(self):
        lines = []
        for index, font in enumerate(self._fonts, start=1):
            label = f"{index} {font}"
            lines.append(f'== {label}\n#font-sample("{label}", "{font}")\n')
        return "\n".join(lines)


class TypstCatalog:
    def __init__(self, fonts, ui_text, samples, ui_lang):
        self._fonts = fonts
        self._ui = ui_text
        self._samples = samples
        self._ui_lang = ui_lang

    def render(self):
        header = f'''#set page(margin: 1.5cm, numbering: "1")
#set text(size: 10pt, lang: "{self._ui_lang}")

// Скрываем заголовки шрифтов, оставляя их для оглавления
#show heading.where(level: 2): _ => []

// Титульная страница
#page[
  #set align(center + horizon)

  #text(size: 24pt, weight: "bold")[
    {self._ui.title()}
  ]

  #v(2em)

  #text(size: 14pt)[
    {self._ui.subtitle()}
  ]

  #v(1em)

  #text(size: 12pt, fill: rgb("#666"))[
    {self._ui.auto_generated()}
  ]

  #v(0.5em)

  #text(size: 11pt, fill: rgb("#888"))[
    {datetime.now().strftime("%d.%m.%Y %H:%M")}
  ]

  #v(2em)

  #block(
    width: 80%,
    inset: 15pt,
    fill: rgb("#f0f0f0"),
    radius: 5pt
  )[
    #text(size: 10pt)[
      {self._ui.total_fonts()} *{len(self._fonts)}*

      #v(0.5em)

      {self._ui.description()}
    ]
  ]
]

// Содержание
#page[
  #outline(
    title: [{self._ui.toc_title()}],
    indent: auto,
  )
]

{self._samples.render()}

// Заголовок раздела с образцами
= {self._ui.samples_heading()}

'''

        return header + FontBlocks(self._fonts).render()
