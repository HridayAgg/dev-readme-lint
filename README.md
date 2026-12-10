# Dev Readme Lint

A linter that checks README files for missing required sections

[Landing page](landing/index.html) - what it is, who it is for, and how to run it on one page.

## Status

Stub. The only behaviour today is `greet()`, which exists so that CI is green
from the first commit. Replace it with the real product.

## Run

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"

python -m pytest
python -m dev_readme_lint.cli Tester
```

Run the CLI without installing it, if you prefer:

```bash
PYTHONPATH=src python -m dev_readme_lint.cli Tester
```

## Layout

```
src/dev_readme_lint/   product code (renamed to the slug on scaffold)
tests/                  pytest tests; keep this suite green at all times
SPEC.md                 what the product is and when it is done
AGENTS.md               rules for coding agents
.github/                CI, PR template, issue template
```

## Contributing

Never commit to `main`. Work on a branch in a git worktree, open a PR, and
squash-merge it once CI is green. `AGENTS.md` has the details; the helper is
`~/dev/scripts/factory/pr.sh <worktree> "<title>"`.
