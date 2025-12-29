import io

import pytest

from src.io.console_io import Console, Exit


def test_console_outputs_and_exit():
    out = io.StringIO()
    err = io.StringIO()
    console = Console(out, err)
    console.say("Hello")
    console.error("Oops")
    assert "Hello" in out.getvalue()
    assert "Error:" in err.getvalue()
    assert "Oops" in err.getvalue()
    with pytest.raises(SystemExit) as exc:
        Exit(console).fail("Boom")
    assert exc.value.code == 1
