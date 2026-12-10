"""Unit tests for README section detection and matching."""

from dev_readme_lint.core import (
    DEFAULT_REQUIRED_SECTIONS,
    extract_headings,
    missing_sections,
    normalize_section,
)


def test_default_required_sections():
    assert DEFAULT_REQUIRED_SECTIONS == ("install", "usage", "license")


def test_extract_atx_headings_at_every_level():
    text = "# One\n## Two\n### Three\n#### Four\n##### Five\n###### Six\n"
    assert extract_headings(text) == ["One", "Two", "Three", "Four", "Five", "Six"]


def test_extract_atx_heading_requires_space_after_hashes():
    assert extract_headings("#NotAHeading\n") == []
    assert extract_headings("####### seven hashes is a paragraph\n") == []


def test_extract_atx_strips_closing_hashes():
    assert extract_headings("## Usage ##\n") == ["Usage"]
    assert extract_headings("## C#\n") == ["C#"]


def test_extract_atx_allows_three_spaces_of_indent():
    assert extract_headings("   ## Install\n") == ["Install"]


def test_extract_atx_rejects_four_spaces_of_indent():
    # Four spaces is an indented code block, not a heading.
    assert extract_headings("    ## Not a heading\n") == []


def test_extract_skips_empty_headings():
    assert extract_headings("#\n#   \n") == []


def test_extract_ignores_headings_inside_backtick_fence():
    text = "# Title\n```\n## Install\n```\n## Usage\n"
    assert extract_headings(text) == ["Title", "Usage"]


def test_extract_ignores_headings_inside_tilde_fence_with_info():
    text = "~~~markdown\n# Install\n~~~\n# Usage\n"
    assert extract_headings(text) == ["Usage"]


def test_extract_backtick_info_with_backticks_is_not_a_fence():
    # CommonMark: a backtick fence's info string may not contain backticks.
    assert extract_headings("```python```\n# Visible\n") == ["Visible"]


def test_extract_fence_closes_on_longer_fence():
    text = "```\n# Hidden\n````\n# Visible\n"
    assert extract_headings(text) == ["Visible"]


def test_extract_unclosed_fence_swallows_the_rest():
    assert extract_headings("```\n# Hidden\n") == []


def test_extract_setext_headings():
    assert extract_headings("Install\n=======\n\nUsage\n-----\n") == ["Install", "Usage"]


def test_extract_setext_needs_preceding_text():
    assert extract_headings("\n---\n") == []


def test_extract_ignores_blockquote_headings():
    assert extract_headings("> ## Install\n") == []


def test_normalize_section():
    assert normalize_section("  Install  ") == "install"
    assert normalize_section("Usage:") == "usage"
    assert normalize_section("Getting   Started") == "getting started"


def test_missing_sections_complete_readme():
    text = "# Project\n## Install\n## Usage\n## License\n"
    assert missing_sections(text) == []


def test_missing_sections_empty_text():
    assert missing_sections("") == ["install", "usage", "license"]


def test_missing_sections_is_case_insensitive():
    text = "## INSTALL\n### uSaGe\n###### LiCeNsE\n"
    assert missing_sections(text) == []


def test_missing_sections_accepts_any_heading_level():
    text = "# Install\n##### Usage\n## License\n"
    assert missing_sections(text) == []


def test_missing_sections_ignores_plain_text_mentions():
    text = "Install with pip and read the usage notes. License: MIT\n"
    assert missing_sections(text) == ["install", "usage", "license"]


def test_missing_sections_ignores_headings_in_code_blocks():
    text = "```\n## Install\n## Usage\n## License\n```\n"
    assert missing_sections(text) == ["install", "usage", "license"]


def test_missing_sections_custom_required_list():
    text = "## Contributing\n## Changelog\n"
    assert missing_sections(text, ["changelog", "contributing"]) == []
    assert missing_sections(text, ["contributing", "support"]) == ["support"]


def test_missing_sections_reports_in_required_order():
    text = "## License\n"
    assert missing_sections(text) == ["install", "usage"]


def test_missing_sections_deduplicates_required_names():
    assert missing_sections("", ["usage", "Usage", "usage"]) == ["usage"]


def test_missing_sections_with_multi_word_names():
    text = "## Getting Started\n"
    assert missing_sections(text, ["getting started"]) == []


def test_missing_sections_heading_with_trailing_colon():
    text = "## Install:\n## Usage:\n## License:\n"
    assert missing_sections(text) == []


def test_missing_sections_accepts_comma_separated_string():
    text = "## Usage\n"
    assert missing_sections(text, "usage") == []
    assert missing_sections(text, "usage,install") == ["install"]


def test_missing_sections_empty_required_list():
    assert missing_sections("# Anything\n", []) == []


def test_missing_sections_skips_blank_required_names():
    assert missing_sections("", ["", "  ", "usage"]) == ["usage"]
