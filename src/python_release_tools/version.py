import re
from pathlib import Path


VERSION_RE = re.compile(r"^\d+\.\d+$")


def read_base_version(version_file: Path) -> str:
    if not version_file.exists():
        raise FileNotFoundError(
            f"VERSION file not found: {version_file}\n"
            "This tool expects a VERSION file with format X.Y in the target project."
        )

    version = version_file.read_text().strip()

    if not VERSION_RE.match(version):
        raise ValueError(
            f"Invalid base version '{version}'. Expected format: X.Y"
        )

    return version
