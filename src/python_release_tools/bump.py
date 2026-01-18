from pathlib import Path

from .git import (
    ensure_git_repo,
    fetch_tags,
    latest_patch,
    create_and_push_tag,
)
from .version import read_base_version


def bump_patch(version_file: Path, dry_run: bool | None = False) -> str:
    #ensure_git_repo()
    fetch_tags()

    base = read_base_version(version_file)
    patch = latest_patch(base) + 1
    tag = f"v{base}.{patch}"

    if dry_run:
        return tag

    create_and_push_tag(tag)
    return tag
