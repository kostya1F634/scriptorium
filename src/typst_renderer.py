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
    def __init__(self, languages, ui_samples):
        self._languages = languages
        self._ui_samples = ui_samples

    def render(self):
        sections = []

        pangrams = [lang.samples().pangram() for lang in self._languages]
        if pangrams:
            sections.append(
                f"""
    // {self._ui_samples.base_label()}
    #text(size: 11pt)[
      {" ".join(pangrams)}
    ]
    #line(length: 100%, stroke: 0.5pt + rgb(\"#ddd\"))
    #v(0.3em)"""
            )

        for index, lang in enumerate(self._languages):
            sample = lang.samples()
            label = sample.styles_label()
            if index != 0:
                label = f"{label} ({lang.code().upper()})"
            sections.append(
                f"""
    // {label}
    #text(size: 10pt)[
      *{sample.bold()}* | _{sample.italic()}_ | *_{sample.bold_italic()}_* | #underline[{sample.underlined()}] | #strike[{sample.strikethrough()}]
    ]"""
            )

        sections.append(
            """
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)"""
        )

        for index, lang in enumerate(self._languages):
            sample = lang.samples()
            label = sample.sizes_label()
            if index != 0:
                label = f"{label} ({lang.code().upper()})"
            sections.append(
                f"""
    // {label}
    #text(size: 8pt)[{sample.small()} (8pt)] |
    {sample.normal()} (10pt) |
    #text(size: 12pt)[{sample.large()} (12pt)] |
    #text(size: 14pt)[{sample.heading()} (14pt)]"""
            )

        sections.append(
            """
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)"""
        )

        sections.append(
            f"""
    // {self._ui_samples.practical_label()}
    #text(size: 10pt)["""
        )
        for lang in self._languages:
            sections.append(f"""
      {lang.samples().practical()}""")
        sections.append(
            """
    ]
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)"""
        )

        sections.append(
            f"""
    // {self._ui_samples.symbols_label()}
    #text(size: 9pt)[
      {self._ui_samples.symbols()}
    ]"""
        )

        function_body = "\n".join(sections)

        return f"""// Функция для отображения образца шрифта
#let font-sample(font-name) = {{
  block(
    width: 100%,
    fill: rgb(\"#f8f8f8\"),
    inset: 12pt,
    radius: 5pt,
    breakable: false,
  )[
    #text(size: 15pt, weight: \"bold\", fill: rgb(\"#2c3e50\"))[#font-name]

    #set text(font: font-name)

    #v(0.4em)
{function_body}
  ]
  v(0.8em)
}}
"""


class FontBlocks:
    def __init__(self, fonts):
        self._fonts = fonts

    def render(self):
        return "\n".join(f'== {font}\n#font-sample("{font}")\n' for font in self._fonts)


class TypstCatalog:
    def __init__(self, fonts, ui_text, samples, ui_lang):
        self._fonts = fonts
        self._ui = ui_text
        self._samples = samples
        self._ui_lang = ui_lang

    def render(self):
        header = f'''#set page(margin: 1.5cm, numbering: "1")
#set text(size: 10pt, lang: "{self._ui_lang}")

// Убираем нумерацию у заголовков второго уровня (названия шрифтов)
#show heading.where(level: 2): it => {{
  block(above: 1.4em, below: 0.8em)[
    #text(size: 13pt, weight: "bold", fill: rgb("#444"))[#it.body]
  ]
}}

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
