"""Command-line entry point for dev_readme_lint."""

import argparse
import sys
from typing import List, Optional, Sequence

from . import __version__
from .core import DEFAULT_REQUIRED_SECTIONS, missing_sections


def parse_required(value: str) -> List[str]:
    """Split a comma-separated ``--require`` value into section names."""
    return [item.strip() for item in value.split(",") if item.strip()]


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="readme-lint",
        description="Report required sections missing from a README.",
    )
    parser.add_argument(
        "readme",
        nargs="?",
        default="README.md",
        help="README file to check (default: README.md)",
    )
    parser.add_argument(
        "--require",
        metavar="SECTIONS",
        default=None,
        help="comma-separated sections that must be present "
        "(default: %s)" % ",".join(DEFAULT_REQUIRED_SECTIONS),
    )
    parser.add_argument("--version", action="version", version=__version__)
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the linter and return an exit status (0 ok, 1 missing, 2 error)."""
    args = build_parser().parse_args(argv)
    required = (
        DEFAULT_REQUIRED_SECTIONS if args.require is None else parse_required(args.require)
    )
    try:
        with open(args.readme, "r", encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print("error: cannot read %s: %s" % (args.readme, exc), file=sys.stderr)
        return 2

    missing = missing_sections(text, required)
    for name in missing:
        print(name)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
