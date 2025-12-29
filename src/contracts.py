from abc import ABC, abstractmethod


class ConsoleContract(ABC):
    @abstractmethod
    def say(self, message):
        pass

    @abstractmethod
    def error(self, message):
        pass


class ExitContract(ABC):
    @abstractmethod
    def fail(self, message):
        pass


class FontsContract(ABC):
    @abstractmethod
    def fonts(self):
        pass


class CompilerContract(ABC):
    @abstractmethod
    def compile(self, input_path, output_path):
        pass


class CatalogContract(ABC):
    @abstractmethod
    def typst(self):
        pass


class OutputContract(ABC):
    @abstractmethod
    def write(self, content):
        pass

    @abstractmethod
    def compile(self, compiler):
        pass

    @abstractmethod
    def report(self, console, content):
        pass


class ExcerptumConfigContract(ABC):
    @abstractmethod
    def excerptums(self):
        pass


class FontsConfigContract(ABC):
    @abstractmethod
    def selection(self, available_fonts):
        pass


class ManuscriptsContract(ABC):
    @abstractmethod
    def languages(self):
        pass

    @abstractmethod
    def presence(self, code):
        pass

    @abstractmethod
    def pack(self, code):
        pass

    @abstractmethod
    def selection(self, codes):
        pass


class OptionsContract(ABC):
    @abstractmethod
    def ui_pack(self, manuscripts):
        pass

    @abstractmethod
    def sample_languages(self, manuscripts):
        pass

    @abstractmethod
    def output_file(self):
        pass

    @abstractmethod
    def report(self, console, excerptum_names):
        pass


class OptionsSourceContract(ABC):
    @abstractmethod
    def options(self):
        pass


class DefaultsContract(ABC):
    @abstractmethod
    def apply(self, parser, available_langs):
        pass

    @abstractmethod
    def validate(self, manuscripts):
        pass


class AppContract(ABC):
    @abstractmethod
    def run(self):
        pass


class BuildContract(ABC):
    @abstractmethod
    def run(self):
        pass
