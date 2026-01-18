from pathlib import Path
from python_release_tools.bump import bump_patch


def bump_patch_empty_repo(tmp_path: Path, monkeypatch):
    version = tmp_path / "VERSION"
    version.write_text("1.2")

    monkeypatch.chdir(tmp_path)

    monkeypatch.setattr(
        "python_release_tools.bump.fetch_tags",
        lambda: None,
    )
    monkeypatch.setattr(
        "python_release_tools.bump.latest_patch",
        lambda _: -1,
    )

    assert bump_patch(version) == "v1.2.0"
