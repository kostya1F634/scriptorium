from src.io.file_storage import OutputFile


class ConsoleStub:
    def __init__(self):
        self.messages = []

    def say(self, message):
        self.messages.append(message)

    def error(self, message):
        self.messages.append(message)


def test_output_report_formats_size(tmp_path):
    output = OutputFile(tmp_path / "out.typ")
    console = ConsoleStub()
    content = "a" * 1024
    output.report(console, content)
    assert any("1.0 KB" in message for message in console.messages)


def test_output_report_formats_megabytes(tmp_path):
    output = OutputFile(tmp_path / "out.typ")
    console = ConsoleStub()
    content = "a" * (1024 * 1024)
    output.report(console, content)
    assert any("1.0 MB" in message for message in console.messages)
