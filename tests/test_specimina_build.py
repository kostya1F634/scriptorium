from src.pipeline.specimina_build import SpeciminaBuild


class CatalogStub:
    def __init__(self, content):
        self._content = content

    def typst(self):
        return self._content


class OutputStub:
    def __init__(self):
        self.actions = []

    def write(self, _content):
        self.actions.append("write")
        return self

    def compile(self, _compiler):
        self.actions.append("compile")
        return self

    def report(self, _console, _content):
        self.actions.append("report")
        return self


class CompilerStub:
    def compile(self, _input_path, _output_path):
        return None


class ConsoleStub:
    def __init__(self):
        self.messages = []

    def say(self, message):
        self.messages.append(message)


def test_specimina_build_pipeline():
    output = OutputStub()
    console = ConsoleStub()
    SpeciminaBuild(CatalogStub("content"), output, CompilerStub(), console).run()
    assert output.actions == ["write", "compile", "report"]
    assert any("Building catalog" in message for message in console.messages)
