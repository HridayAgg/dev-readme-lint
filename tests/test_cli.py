"""Behaviour tests for the command-line entry point."""

import runpy
import sys
from pathlib import Path

import pytest

from dev_readme_lint import __version__
from dev_readme_lint.cli import build_parser, main

CLI_PATH = Path(__file__).resolve().parents[1] / "src" / "dev_readme_lint" / "cli.py"


def test_parser_defaults_to_world():
    args = build_parser().parse_args([])
    assert args.name == "world"


def test_parser_accepts_a_positional_name():
    args = build_parser().parse_args(["factory"])
    assert args.name == "factory"


def test_main_without_arguments_greets_the_world(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == "hello, world"


def test_main_with_a_name_greets_that_name(capsys):
    assert main(["factory"]) == 0
    assert capsys.readouterr().out.strip() == "hello, factory"


def test_main_reads_argv_when_none_is_passed(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["dev_readme_lint", "from-argv"])
    assert main() == 0
    assert capsys.readouterr().out.strip() == "hello, from-argv"


def test_version_flag_prints_version_and_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_unknown_option_is_a_usage_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--not-a-real-option"])
    assert excinfo.value.code == 2
    assert "usage:" in capsys.readouterr().err


def test_extra_positional_arguments_are_rejected(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["one", "two"])
    assert excinfo.value.code == 2
    assert capsys.readouterr().err


def test_module_entry_point_runs_main(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["dev_readme_lint", "module"])
    with pytest.raises(SystemExit) as excinfo:
        runpy.run_path(str(CLI_PATH), run_name="__main__")
    assert excinfo.value.code == 0
    assert capsys.readouterr().out.strip() == "hello, module"
