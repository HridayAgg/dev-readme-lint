"""End-to-end tests for the readme-lint command line interface."""

from pathlib import Path

import pytest

from dev_readme_lint import __version__
from dev_readme_lint.cli import main


def write_readme(tmp_path, text, name="README.md"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_complete_readme_exits_zero(tmp_path, capsys):
    path = write_readme(tmp_path, "# Project\n\n## Install\n\n## Usage\n\n## License\n")
    assert main([str(path)]) == 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_missing_sections_are_listed_on_stdout(tmp_path, capsys):
    path = write_readme(tmp_path, "# Project\n\n## Usage\n")
    assert main([str(path)]) == 1
    assert capsys.readouterr().out.splitlines() == ["install", "license"]


def test_missing_sections_follow_required_order(tmp_path, capsys):
    path = write_readme(tmp_path, "## License\n")
    assert main([str(path)]) == 1
    assert capsys.readouterr().out.splitlines() == ["install", "usage"]


def test_require_overrides_defaults(tmp_path, capsys):
    path = write_readme(tmp_path, "## Usage\n")
    assert main(["--require", "usage", str(path)]) == 0
    assert capsys.readouterr().out == ""

    assert main(["--require", "usage,license", str(path)]) == 1
    assert capsys.readouterr().out.splitlines() == ["license"]


def test_require_matches_case_insensitively(tmp_path, capsys):
    path = write_readme(tmp_path, "## INSTALL\n\n### uSaGe\n")
    assert main(["--require", "Install,USAGE", str(path)]) == 0
    assert capsys.readouterr().out == ""


def test_require_ignores_spaces_around_commas(tmp_path, capsys):
    path = write_readme(tmp_path, "## Install\n## Usage\n")
    assert main(["--require", " install , usage ", str(path)]) == 0


def test_require_with_empty_value_disables_checks(tmp_path, capsys):
    path = write_readme(tmp_path, "# Nothing here\n")
    assert main(["--require", "", str(path)]) == 0


def test_defaults_to_readme_md_in_working_directory(tmp_path, monkeypatch, capsys):
    (tmp_path / "README.md").write_text(
        "## Install\n## Usage\n## License\n", encoding="utf-8"
    )
    monkeypatch.chdir(tmp_path)
    assert main([]) == 0
    assert capsys.readouterr().out == ""


def test_empty_readme_reports_all_defaults(tmp_path, capsys):
    path = write_readme(tmp_path, "")
    assert main([str(path)]) == 1
    assert capsys.readouterr().out.splitlines() == ["install", "usage", "license"]


def test_missing_file_reports_error(tmp_path, capsys):
    path = tmp_path / "does-not-exist.md"
    assert main([str(path)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "error" in captured.err
    assert "does-not-exist.md" in captured.err


def test_directory_path_reports_error(tmp_path, capsys):
    assert main([str(tmp_path)]) == 2
    assert "error" in capsys.readouterr().err


def test_undecodable_file_reports_error(tmp_path, capsys):
    path = tmp_path / "README.md"
    path.write_bytes(b"\xff\xfe\x00")
    assert main([str(path)]) == 2
    assert "error" in capsys.readouterr().err


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_project_readme_passes_its_own_linter(capsys):
    readme = Path(__file__).resolve().parents[1] / "README.md"
    assert main([str(readme)]) == 0
    assert capsys.readouterr().out == ""
