"""Edge cases for the package's public surface."""

import dev_readme_lint
from dev_readme_lint import greet


def test_greet_empty_name():
    assert greet("") == "hello, "


def test_greet_keeps_unicode_intact():
    assert greet("naïve café ☃") == "hello, naïve café ☃"


def test_greet_does_not_reinterpret_format_placeholders():
    assert greet("{0}") == "hello, {0}"


def test_every_exported_name_exists():
    for name in dev_readme_lint.__all__:
        assert hasattr(dev_readme_lint, name)
