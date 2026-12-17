import runpy

import mock

from data import model
from test.fixtures import *


def test_disableabuser_disables_namespace(initialized_db, capsys):
    # The script parses its arguments and runs as soon as it is loaded, so run it
    # as a module with patched argv and answer "y" at the confirmation prompt.
    argv = ["disableabuser.py", "devtable", "dockerfilebuild"]
    with mock.patch("sys.argv", argv), mock.patch("builtins.input", return_value="y"):
        runpy.run_module("util.disableabuser", run_name="__main__")

    out = capsys.readouterr().out
    assert "User devtable has 0 queued builds in their namespace" in out
    assert "Namespace devtable disabled" in out
    assert not model.user.get_namespace_user("devtable").enabled
