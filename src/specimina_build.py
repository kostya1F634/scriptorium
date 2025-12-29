from src.contracts import BuildContract


class SpeciminaBuild(BuildContract):
    def __init__(self, catalog, output, compiler, console):
        self._catalog = catalog
        self._output = output
        self._compiler = compiler
        self._console = console

    def run(self):
        self._console.say("[accent][bold]Building catalog...[/bold][/accent]")
        content = self._catalog.typst()
        self._output.write(content)
        self._console.say("[accent][bold]Compiling Typst...[/bold][/accent]")
        self._output.compile(self._compiler)
        self._output.report(self._console, content)
