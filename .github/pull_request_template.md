## What changed

<!-- One or two sentences. What is different after this PR? -->

## Why

Closes #

## How to test

```bash
python -m pytest
PYTHONPATH=src python -m dev_readme_lint.cli Tester
```

## Checklist

- [ ] Scope matches `SPEC.md` and the linked issue
- [ ] `python -m pytest` passes locally
- [ ] New behaviour has a test; bug fix has a regression test
- [ ] No secrets, tokens, personal data or debug prints
- [ ] No unrelated refactors or dependency changes
- [ ] `SPEC.md` updated if behaviour or scope changed

## Notes for the reviewer

<!-- Risks, follow-ups, anything you deliberately did not do. -->
