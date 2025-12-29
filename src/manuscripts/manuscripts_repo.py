from types import MappingProxyType

from src.config.project_settings import (
    EXCERPTUM_DIRNAME,
    REQUIRED_EXCERPTUM_FIELDS,
    REQUIRED_UI_KEYS,
    UI_FILENAME,
)
from src.contracts import ManuscriptsContract
from src.io.file_storage import _JsonDocument


class _UiText:
    def __init__(self, data, exit_handler, path):
        self._data = MappingProxyType(dict(data))
        self._exit = exit_handler
        self._path = path

    def _payload(self):
        missing = [key for key in REQUIRED_UI_KEYS if key not in self._data]
        if missing:
            self._exit.fail(
                f"Missing required keys in {self._path}: {', '.join(missing)}"
            )
        return self._data

    def cover(self, font_count, timestamp):
        data = self._payload()
        return f"""// Титульная страница
#page[
  #set align(center + horizon)

  #text(size: 24pt, weight: "bold")[
    {data["title"]}
  ]

  #v(2em)

  #text(size: 14pt)[
    {data["subtitle"]}
  ]

  #v(1em)

  #text(size: 12pt, fill: rgb("#666"))[
    {data["auto_generated"]}
  ]

  #v(0.5em)

  #text(size: 11pt, fill: rgb("#888"))[
    {timestamp}
  ]

  #v(2em)

  #block(
    width: 80%,
    inset: 15pt,
    fill: rgb("#f0f0f0"),
    radius: 5pt
  )[
    #text(size: 10pt)[
      {data["total_fonts"]} *{font_count}*

      #v(0.5em)

      {data["description"]}
    ]
  ]
]
"""

    def outline(self):
        data = self._payload()
        return f"""// Содержание
#page[
  #outline(
    title: [{data["toc_title"]}],
    indent: auto,
  )
]
"""

    def samples_title(self):
        data = self._payload()
        return f"""// Заголовок раздела с образцами
= {data["samples_heading"]}
"""


class _SampleExcerptum:
    def __init__(self, data, required_fields, exit_handler, path):
        self._data = MappingProxyType(dict(data))
        self._required = tuple(required_fields)
        self._exit = exit_handler
        self._path = path

    def _payload(self):
        missing = [key for key in self._required if key not in self._data]
        if missing:
            self._exit.fail(
                f"Missing required keys in {self._path}: {', '.join(missing)}"
            )
        return self._data

    def label(self):
        return self._payload()["label"]

    def value(self, key):
        return self._payload()[key]


class _SampleExcerptums:
    def __init__(self, excerptums, exit_handler):
        self._excerptums = MappingProxyType(dict(excerptums))
        self._exit = exit_handler

    def excerptum(self, name):
        if name not in self._excerptums:
            self._exit.fail(f"Unknown excerptum name: {name}")
        return self._excerptums[name]


class _LanguagePack:
    def __init__(self, code, ui_text, sample_text):
        self._code = code
        self._ui = ui_text
        self._samples = sample_text

    def excerptum(self, name):
        return self._samples.excerptum(name)

    def label(self, base_label):
        return f"{base_label} ({self._code.upper()})"

    def catalog(self, fonts, samples):
        from src.render.typst_renderer import TypstCatalog

        return TypstCatalog(fonts, self._ui, samples, self._code)


class Manuscripts(ManuscriptsContract):
    def __init__(self, base_dir, excerptum_names, exit_handler):
        self._base_dir = base_dir
        self._excerptum_names = tuple(excerptum_names)
        self._exit = exit_handler

    def languages(self):
        return tuple(lang_dir.name for lang_dir in self._language_dirs())

    def presence(self, code):
        return code in self.languages()

    def pack(self, code):
        for lang_dir in self._language_dirs():
            if lang_dir.name == code:
                return self._language_pack(lang_dir)
        self._exit.fail(f"Language not found: {code}")

    def selection(self, codes):
        return tuple(self.pack(code) for code in codes)

    def _language_dirs(self):
        if not self._base_dir.is_dir():
            self._exit.fail(f"Directory not found: {self._base_dir}")
        if not self._excerptum_names:
            self._exit.fail("Excerptum list is empty.")
        dirs = [
            lang_dir
            for lang_dir in sorted(self._base_dir.iterdir())
            if lang_dir.is_dir()
        ]
        if not dirs:
            self._exit.fail("No language data found in manuscripts.")
        return dirs

    def _language_pack(self, lang_dir):
        ui_path = lang_dir / UI_FILENAME
        ui_data = _JsonDocument(ui_path, self._exit).content()
        ui_text = _UiText(ui_data, self._exit, ui_path)
        excerptum_dir = lang_dir / EXCERPTUM_DIRNAME
        if not excerptum_dir.is_dir():
            self._exit.fail(f"Directory not found: {excerptum_dir}")
        excerptums = {}
        for excerptum_name in self._excerptum_names:
            required_fields = REQUIRED_EXCERPTUM_FIELDS.get(excerptum_name)
            if required_fields is None:
                self._exit.fail(f"Unknown excerptum name: {excerptum_name}")
            excerptum_path = excerptum_dir / f"{excerptum_name}.json"
            excerptum_data = _JsonDocument(excerptum_path, self._exit).content()
            excerptums[excerptum_name] = _SampleExcerptum(
                excerptum_data, required_fields, self._exit, excerptum_path
            )
        sample_text = _SampleExcerptums(excerptums, self._exit)
        return _LanguagePack(lang_dir.name, ui_text, sample_text)
