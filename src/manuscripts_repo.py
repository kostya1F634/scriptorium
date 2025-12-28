from src.file_storage import JsonFile
from src.project_settings import (
    EXCERPTUM_DIRNAME,
    REQUIRED_EXCERPTUM_FIELDS,
    REQUIRED_UI_KEYS,
    UI_FILENAME,
)


class UiText:
    def __init__(self, data, exit_handler, path):
        self._data = data
        self._validate(exit_handler, path)

    def _validate(self, exit_handler, path):
        missing = [key for key in REQUIRED_UI_KEYS if key not in self._data]
        if missing:
            exit_handler.because(
                f"Ошибка: в {path} отсутствуют ключи: {', '.join(missing)}"
            )

    def title(self):
        return self._data["title"]

    def subtitle(self):
        return self._data["subtitle"]

    def auto_generated(self):
        return self._data["auto_generated"]

    def total_fonts(self):
        return self._data["total_fonts"]

    def description(self):
        return self._data["description"]

    def toc_title(self):
        return self._data["toc_title"]

    def samples_heading(self):
        return self._data["samples_heading"]


class SampleExcerptum:
    def __init__(self, data, required_fields, exit_handler, path):
        self._data = data
        self._validate(required_fields, exit_handler, path)

    def _validate(self, required_fields, exit_handler, path):
        missing = [key for key in required_fields if key not in self._data]
        if missing:
            exit_handler.because(
                f"Ошибка: в {path} отсутствуют ключи: {', '.join(missing)}"
            )

    def label(self):
        return self._data["label"]

    def value(self, key):
        return self._data[key]


class SampleExcerptums:
    def __init__(self, excerptums, exit_handler):
        self._excerptums = dict(excerptums)
        self._exit = exit_handler

    def excerptum(self, name):
        if name not in self._excerptums:
            self._exit.because(f"Ошибка: неизвестная excerptum образцов: {name}")
        return self._excerptums[name]


class LanguagePack:
    def __init__(self, code, ui_text, sample_text):
        self._code = code
        self._ui = ui_text
        self._samples = sample_text

    def code(self):
        return self._code

    def ui(self):
        return self._ui

    def samples(self):
        return self._samples


class Manuscripts:
    def __init__(self, base_dir, excerptum_names, exit_handler):
        self._base_dir = base_dir
        self._excerptum_names = list(excerptum_names)
        self._exit = exit_handler
        self._packs = self._load()

    def _load(self):
        if not self._base_dir.is_dir():
            self._exit.because(f"Ошибка: директория не найдена: {self._base_dir}")

        if not self._excerptum_names:
            self._exit.because("Ошибка: список excerptum образцов пуст.")

        packs = {}
        for lang_dir in sorted(self._base_dir.iterdir()):
            if not lang_dir.is_dir():
                continue
            ui_path = lang_dir / UI_FILENAME
            ui_data = JsonFile(ui_path, self._exit).read()
            ui_text = UiText(ui_data, self._exit, ui_path)
            excerptum_dir = lang_dir / EXCERPTUM_DIRNAME
            if not excerptum_dir.is_dir():
                self._exit.because(f"Ошибка: директория не найдена: {excerptum_dir}")
            excerptums = {}
            for excerptum_name in self._excerptum_names:
                required_fields = REQUIRED_EXCERPTUM_FIELDS.get(excerptum_name)
                if required_fields is None:
                    self._exit.because(
                        f"Ошибка: неизвестная excerptum образцов: {excerptum_name}"
                    )
                excerptum_path = excerptum_dir / f"{excerptum_name}.json"
                excerptum_data = JsonFile(excerptum_path, self._exit).read()
                excerptums[excerptum_name] = SampleExcerptum(
                    excerptum_data, required_fields, self._exit, excerptum_path
                )
            sample_text = SampleExcerptums(excerptums, self._exit)
            packs[lang_dir.name] = LanguagePack(lang_dir.name, ui_text, sample_text)

        if not packs:
            self._exit.because("Ошибка: не найдены языковые данные в manuscripts.")

        return packs

    def languages(self):
        return sorted(self._packs.keys())

    def has(self, code):
        return code in self._packs

    def pack(self, code):
        if code not in self._packs:
            self._exit.because(f"Ошибка: язык не найден: {code}")
        return self._packs[code]

    def select(self, codes):
        return [self.pack(code) for code in codes]
