from src.pipeline.fonts_selection import FontsSelection


class ConsoleStub:
    def __init__(self):
        self.messages = []

    def say(self, message):
        self.messages.append(message)

    def error(self, message):
        self.messages.append(message)


class FontsSourceStub:
    def __init__(self, fonts):
        self._fonts = tuple(fonts)

    def fonts(self):
        return self._fonts


class FontsFilterStub:
    def __init__(self, filtered):
        self._filtered = tuple(filtered)

    def selection(self, _available):
        return self._filtered


def test_fonts_selection_summarizes_filter():
    console = ConsoleStub()
    fonts = tuple(f"Font {index}" for index in range(10))
    filtered = tuple(f"Font {index}" for index in range(8))
    selection = FontsSelection(
        FontsSourceStub(fonts), FontsFilterStub(filtered), console
    )
    selection.fonts()
    assert any("Font filter applied" in message for message in console.messages)
    assert any("... +3 more" in message for message in console.messages)
