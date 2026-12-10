# dev-readme-lint

A linter that checks README files for missing required sections.

By default a README must have `Install`, `Usage` and `License` headings, at any
level and in any case. The linter prints the missing names, one per line, and
exits non-zero if anything is missing.

## Install

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Usage

Lint `README.md` in the current directory:

```bash
readme-lint
```

Lint a specific file:

```bash
readme-lint docs/CONTRIBUTING.md
```

Require your own sections instead of the defaults:

```bash
readme-lint --require "getting started,contributing" README.md
```

A complete README exits zero and prints nothing; a README missing sections
prints each missing name and exits 1:

```console
$ readme-lint README.md
install
license
$ echo $?
1
```

A file that cannot be read exits 2 with an error on stderr. Run the tests with:

```bash
python -m pytest
```

## License

No license file has been added to this repository yet.
