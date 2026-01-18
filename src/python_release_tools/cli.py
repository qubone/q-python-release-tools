import argparse
import sys
from pathlib import Path

from .bump import bump_patch


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="release-tools",
        description="Version bumping and release utilities",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    bump_patch_cmd = subparsers.add_parser(
        "bump-patch",
        help="Bump patch version and create a git tag",
    )
    bump_patch_cmd.add_argument(
        "--version-file",
        type=Path,
        default=Path("VERSION"),
    )
    bump_patch_cmd.add_argument(
        "--dry-run",
        action="store_true",
    )

    args = parser.parse_args()

    try:
        if args.command == "bump-patch":
            tag = bump_patch(args.version_file, args.dry_run)
            print(tag)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
