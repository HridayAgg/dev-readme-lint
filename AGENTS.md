# Agent instructions

You are a coding agent working on **dev-readme-lint** inside an automated software
factory. The factory is a workflow, not a harness: the same four beats work in
OpenCode, DSH or any other agent, and each beat has a skill.

## The four beats

```
Isolate  ->  Build  ->  Prove  ->  Ship
new-feature   code-structure   evidence-driven-testing   before-and-after + greploop
                                                          ^        |
                                                          +--------+
                                                    loop until 5/5
```

1. **Isolate** - start every task in its own git worktree branched from
   `origin/main` (`new-feature`, or `using-git-worktrees`). Never build on
   `main`, never reuse another agent's worktree or branch.
2. **Build** - keep reusable logic in a service layer with explicit inputs and
   structured returns; actions orchestrate the why and when (`code-structure`).
3. **Prove** - verify with the repo's checks plus runtime evidence. Capture the
   broken state before fixing, the working state after
   (`evidence-driven-testing`; fall back to `before-and-after` when the
   recorder cannot run here).
4. **Ship** - open the PR with the proof embedded. Run `greploop` (or
   `greploop-apps` for a large PR) until Greptile reports 5/5 with zero
   unresolved comments, then present the PR URL. Clean up prose with `unslop`
   before writing commit messages, PR titles or docs.

If a skill is not installed on this box, follow the beat by hand as described
above - the beat is the rule, the skill is the shortcut.


## Design work

For anything with a user interface, load the design skills before writing
markup: `design-taste-frontend` (tasteskill 2.5.1, Leonxlnx/taste-skill -
the anti-slop gate: real photos/product UI, one system, no AI tells),
`frontend-design`, `impeccable` and `ui-ux-pro-max` (owner rule,
2026-12-08: always use them for UI work). They carry the typography, spacing,
color and interaction guidance; this file only adds the product-specific
constraints. Installed at `~/.agents/skills/` on the box; if a skill folder
is missing (`~/.agents/skills/<name>/SKILL.md`), run
`npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend`
for taste, and fetch the others the same way, before writing UI code.

## 1. Read before you write

1. Read `SPEC.md` in full - the frontmatter says whether the product is
   `draft`, `ready`, `building` or `shipped`.
2. Read the task/issue you were given. If the task is not in `SPEC.md` and not
   an open issue, stop and ask for it in writing.
3. Read the files you intend to touch before editing them.

If the spec and the task disagree, the spec wins. Ask, do not guess.

## 2. Work on a branch in a worktree - never on `main`

```bash
git -C ~/dev/projects/dev-readme-lint worktree add \
  ~/dev/worktrees/dev-readme-lint/<job-id> -b factory/<job-id> origin/main
cd ~/dev/worktrees/dev-readme-lint/<job-id>
```

`main` is protected: it takes a pull request plus the `ci` check. Never
`git push` to `main`, never `--force`, never commit straight onto it. Work
happens on `factory/<job-id>` branches, one job per branch.

## 3. Keep diffs small

- One concern per branch. A bugfix does not carry a refactor.
- Aim for under ~300 changed lines. If it is bigger, split the task.
- No drive-by reformatting, no renames you were not asked for, no new
  dependencies without asking.
- Delete dead code you introduced; leave unrelated dead code alone.

## 4. Run the tests before every commit

```bash
python -m pytest
python -m ruff check src tests     # if ruff is configured
```

Both must pass before you commit, and CI must be green before the PR is
merged. If a test is wrong, say so in the PR - do not delete it to go green.

## 5. Never touch secrets

- Do not read, print, commit or paste `.env`, `*.pem`, `*.key`, tokens, API
  keys or credentials from anywhere on the machine.
- Secrets arrive at runtime through environment variables. Reference
  `os.environ["NAME"]`; never bake a value into code, a test, a log line, a
  commit message or a PR body.
- If a task needs a secret you do not have, stop and ask. Do not invent one.

## 6. Free models and free dependencies only

- Use free/zero-cost models and APIs. No paid inference, no paid SaaS, no
  trial that ends in a charge.
- No new runtime dependency without approval. Standard library first; `pytest`
  and `ruff` are the only expected dev dependencies.
- Target Python 3.9 syntax (what this machine runs). CI runs 3.12, so do not
  rely on version-specific behaviour.

## 7. Ship it

```bash
~/dev/scripts/factory/pr.sh ~/dev/worktrees/dev-readme-lint/<job-id> "<title>"
```

The helper commits everything, pushes the branch and opens the PR. Then:

- Embed the proof in the PR body: before/after screenshots, a recorded test
  video, or measured output pairs when the change has no visible surface.
- Watch CI. Fix failures on the same branch.
- Run `greploop` (or `greploop-apps` when Greptile refuses the PR size) and keep
  fixing until it reports **5/5 with zero unresolved comments**. Do not claim a
  partial run succeeded.
- Present the PR URL and stop. **Never merge the PR yourself** - merging is the
  factory's separate step (or a human's), after the proof and CI are reviewed.
- After merge, remove the worktree:
  `git -C ~/dev/projects/dev-readme-lint worktree remove ~/dev/worktrees/dev-readme-lint/<job-id>`

## Definition of done

- [ ] `python -m pytest` passes locally.
- [ ] CI is green on the PR.
- [ ] Proof is embedded in the PR (before/after or measured output).
- [ ] Greploop reached 5/5 with no unresolved comments.
- [ ] `SPEC.md` / `README.md` updated if behaviour or usage changed.
- [ ] For actual software (not a game): `landing/index.html` exists, `README.md`
      links to it, and its guard test passes.
- [ ] No secrets, no debug prints, no commented-out code left behind.
- [ ] PR description says what changed and how it was tested.
