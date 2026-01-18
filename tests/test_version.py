from pathlib import Path
import pytest

from python_release_tools.version import read_base_version


def test_valid_version(tmp_path):
    f = tmp_path / "VERSION"
    f.write_text("1.2")
    assert read_base_version(f) == "1.2"


def test_invalid_version(tmp_path):
    f = tmp_path / "VERSION"
    f.write_text("1.2.3")
    with pytest.raises(ValueError):
        read_base_version(f)


def test_missing_version(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_base_version(tmp_path / "VERSION")
