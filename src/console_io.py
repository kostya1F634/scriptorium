class Console:
    def __init__(self, out, err):
        self._out = out
        self._err = err

    def say(self, message):
        print(message, file=self._out)

    def error(self, message):
        print(message, file=self._err)


class Exit:
    def __init__(self, console):
        self._console = console

    def because(self, message):
        self._console.error(message)
        raise SystemExit(1)
