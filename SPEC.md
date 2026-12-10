---
id: dev-readme-lint
title: A linter that checks README files for missing required sections
stack: python
priority: 3
status: draft
acceptance:
  - each required section is matched case-insensitively as a Markdown heading at any level
  - missing sections are listed by name on stdout and the exit code is non-zero; a complete README exits zero
  - `--require a,b,c` overrides the default required-section list
  - `python3 -m pytest` covers section detection, case handling, custom lists and exit codes
---

## What it is

A CLI that scans a README.md and reports missing top-level sections from a required list (install, usage, license by default, overridable with flags), exiting non-zero when any are missing.

## Prove

Prove: `python3 -m pytest` passes; include a README section with usage examples.
