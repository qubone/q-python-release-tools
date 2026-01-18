import subprocess
import re


def git(*args: str) -> str:
    return subprocess.check_output(
        ["git", *args],
        text=True,
    ).strip()


def ensure_git_repo() -> None:
    try:
        git("rev-parse", "--git-dir")
    except subprocess.CalledProcessError:
        raise RuntimeError("Not inside a git repository")


def fetch_tags() -> None:
    subprocess.run(["git", "fetch", "--tags"], check=True)


def list_tags() -> list[str]:
    output = git("tag")
    return output.splitlines() if output else []


def create_and_push_tag(tag: str) -> None:
    subprocess.run(["git", "tag", tag], check=True)
    subprocess.run(["git", "push", "origin", tag], check=True)


def latest_patch(base_version: str) -> int:
    pattern = re.compile(rf"^v{re.escape(base_version)}\.(\d+)$")
    patches = [
        int(m.group(1))
        for tag in list_tags()
        if (m := pattern.match(tag))
    ]
    return max(patches, default=-1)
