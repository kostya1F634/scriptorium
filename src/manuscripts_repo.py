from src.file_storage import JsonFile
from src.project_settings import (
    REQUIRED_SAMPLE_KEYS,
    REQUIRED_UI_KEYS,
    SAMPLES_FILENAME,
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


class SampleText:
    def __init__(self, data, exit_handler, path):
        self._data = data
        self._validate(exit_handler, path)

    def _validate(self, exit_handler, path):
        missing = [key for key in REQUIRED_SAMPLE_KEYS if key not in self._data]
        if missing:
            exit_handler.because(
                f"Ошибка: в {path} отсутствуют ключи: {', '.join(missing)}"
            )

    def base_label(self):
        return self._data["base_label"]

    def styles_label(self):
        return self._data["styles_label"]

    def sizes_label(self):
        return self._data["sizes_label"]

    def practical_label(self):
        return self._data["practical_label"]

    def symbols_label(self):
        return self._data["symbols_label"]

    def pangram(self):
        return self._data["pangram"]

    def bold(self):
        return self._data["bold"]

    def italic(self):
        return self._data["italic"]

    def bold_italic(self):
        return self._data["bold_italic"]

    def underlined(self):
        return self._data["underlined"]

    def strikethrough(self):
        return self._data["strikethrough"]

    def small(self):
        return self._data["small"]

    def normal(self):
        return self._data["normal"]

    def large(self):
        return self._data["large"]

    def heading(self):
        return self._data["heading"]

    def practical(self):
        return self._data["practical"]

    def symbols(self):
        return self._data["symbols"]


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
    def __init__(self, base_dir, exit_handler):
        self._base_dir = base_dir
        self._exit = exit_handler
        self._packs = self._load()

    def _load(self):
        if not self._base_dir.is_dir():
            self._exit.because(f"Ошибка: директория не найдена: {self._base_dir}")

        packs = {}
        for lang_dir in sorted(self._base_dir.iterdir()):
            if not lang_dir.is_dir():
                continue
            ui_path = lang_dir / UI_FILENAME
            samples_path = lang_dir / SAMPLES_FILENAME
            ui_data = JsonFile(ui_path, self._exit).read()
            samples_data = JsonFile(samples_path, self._exit).read()
            ui_text = UiText(ui_data, self._exit, ui_path)
            sample_text = SampleText(samples_data, self._exit, samples_path)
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
