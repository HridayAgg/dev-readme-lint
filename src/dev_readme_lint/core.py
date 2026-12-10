"""Section detection and matching for README files.

The module is deliberately pure: it takes Markdown text and returns data, so
the CLI (and tests) never need a file system to exercise it.
"""

import re
from typing import List, Sequence, Tuple

#: Sections every README is expected to have unless ``--require`` overrides them.
DEFAULT_REQUIRED_SECTIONS: Tuple[str, ...] = ("install", "usage", "license")

_ATX_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
_SETEXT_RE = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_CLOSING_HASHES_RE = re.compile(r"(?:^|[ \t]+)#+[ \t]*$")
_WHITESPACE_RE = re.compile(r"\s+")


def _atx_text(raw: str) -> str:
    """Return the text of an ATX heading, without its optional closing hashes."""
    return _CLOSING_HASHES_RE.sub("", raw.strip()).strip()


def extract_headings(text: str) -> List[str]:
    """Return the text of every non-empty Markdown heading in *text*.

    ATX headings (``# Title``) at any level and setext headings (``Title``
    underlined with ``=`` or ``-``) are recognised. Headings inside fenced
    code blocks are ignored, and so are lines indented four or more spaces
    (indented code).
    """
    headings: List[str] = []
    fence_char = ""
    fence_length = 0
    previous = ""
    for line in text.splitlines():
        if fence_char:
            stripped = line.strip()
            if len(stripped) >= fence_length and stripped and set(stripped) == {fence_char}:
                fence_char = ""
                fence_length = 0
            previous = ""
            continue

        fence = _FENCE_RE.match(line)
        # A backtick fence's info string may not contain backticks (CommonMark).
        if fence and not (fence.group(1)[0] == "`" and "`" in fence.group(2)):
            marker = fence.group(1)
            fence_char = marker[0]
            fence_length = len(marker)
            previous = ""
            continue

        atx = _ATX_RE.match(line)
        if atx:
            heading = _atx_text(atx.group(2) or "")
            if heading:
                headings.append(heading)
            previous = ""
            continue

        if previous and _SETEXT_RE.match(line):
            headings.append(previous.strip())
            previous = ""
            continue

        previous = line if line.strip() else ""
    return headings


def normalize_section(name: str) -> str:
    """Normalise a section name for case-insensitive comparison."""
    return _WHITESPACE_RE.sub(" ", name.strip().rstrip(":")).strip().casefold()


def missing_sections(
    text: str,
    required: Sequence[str] = DEFAULT_REQUIRED_SECTIONS,
) -> List[str]:
    """Return the required sections that no heading in *text* provides.

    Matching is case-insensitive and ignores surrounding whitespace, repeated
    spaces and a trailing colon. The result keeps the order of *required* and
    reports each name once.
    """
    if isinstance(required, str):
        required = required.split(",")

    present = {normalize_section(heading) for heading in extract_headings(text)}
    missing: List[str] = []
    seen = set()
    for name in required:
        key = normalize_section(name)
        if not key or key in seen:
            continue
        seen.add(key)
        if key not in present:
            missing.append(name.strip())
    return missing
