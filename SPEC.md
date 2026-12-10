---
id: dev-readme-lint
title: Dev Readme Lint
stack: python3
status: draft
description: "A linter that checks README files for missing required sections"
acceptance_criteria:
  - CI is green on main within 2 minutes of a push.
  - The CLI runs from a clean checkout with python -m dev_readme_lint.cli.
  - pytest passes locally and in CI.
  - landing page at landing/index.html for actual software only (never games), a single static file with inline CSS, no build step and no external CDN/fonts/network assets, viewable at /landing/ with python3 -m http.server; it carries the product title, what it is, who it is for, v1-only features, accurate install/run steps from the README, one concrete example and a README link, README.md links to it, and a guard test fails if it is missing or lacks the title or run instructions
---

# Dev Readme Lint

## Problem

<!-- What problem does this product solve? One or two paragraphs. -->

## Users

<!-- Who uses it, and in what situation? -->

## Scope (v1)

<!-- Bullet the smallest thing that is useful. Nothing aspirational. -->

## Non-goals

<!-- What this product deliberately does not do. -->

## Acceptance criteria

- [ ] CI is green on `main` within 2 minutes of a push.
- [ ] The CLI runs from a clean checkout:
      `PYTHONPATH=src python -m dev_readme_lint.cli Tester`
- [ ] `python -m pytest` passes locally and in CI.
- [ ] `README.md` explains how to run it.
- [ ] landing page at landing/index.html (actual software only, never games): single static file, inline CSS, no build or network assets; title, what it is, who it is for, v1-only features, accurate install/run steps, one example, README link; README.md links to it; guard test

Games are excluded from the landing-page criterion; see the factory backlog template for the classification.

## Open questions

<!-- Anything an agent must not guess about. Ask before building. -->
