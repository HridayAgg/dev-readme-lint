"""dev_readme_lint - stub package for a factory product."""

__all__ = ["__version__", "greet"]

__version__ = "0.1.0"

def greet(name: str = "world") -> str:
    """Return a friendly greeting for ``name``."""
    return "hello, {0}".format(name)
