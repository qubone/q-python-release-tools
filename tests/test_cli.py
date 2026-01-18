from python_release_tools.cli import main
import pytest


def _cli_help(capsys):
    with pytest.raises(SystemExit):
        main(["--help"])

    captured = capsys.readouterr()
    output = captured.out + captured.err

    assert "bump-patch" in output
