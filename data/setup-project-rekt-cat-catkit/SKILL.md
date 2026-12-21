---
name: setup-project
description: Adds the kit's project files (CLAUDE.md, Git hooks, secret scan, CI, docs) to a new or existing project, showing the plan first and never overwriting a file.
disable-model-invocation: true
argument-hint: "[web|python|unity|android]"
---

Set this project up with CatKit. Argument: $ARGUMENTS

## Rules

- Never overwrite, delete or commit. The program writes a clashing file next to the original as `*.catkit-proposed`.
- Ask before every change to an existing file, before installing anything, and before switching Git hooks on.
- Never read or print `.env*` or key files.

## 1. Look

Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/setup-project.mjs"` with `--stack` if one was given (without `--apply` it only
shows the plan). Look at the project: is it new or does it have code, tests, CI, its own CLAUDE.md or hooks?

## 2. For a project that already has code, first

1. Make sure the work is committed (ask), then create a branch: `git switch -c chore/adopt-catkit`.
2. Scan the whole history for secrets before changing anything: `gitleaks git --no-banner --redact=100`. If it finds
   something that looks real, stop: rotating it comes first. Never repeat a value.

## 3. Ask (skip what the project already answers)

Each question with a recommended answer: which stack (if unclear); the project's name and a two-line purpose; is
the repository public; which outside services it uses (database, hosting, files, payments); do the detected test, lint and
type commands look right; and
should session notes (handoff, deltas, session list) stay **local** (recommended) or be committed?

## 4. Apply, after a yes

Show the plan, then run the program again with `--apply --name "..." --purpose "..."` (and `--stack`).

## 5. Merge the proposals

For each `*.catkit-proposed` file: read both, show what the kit's version adds, and ask: keep yours, take the kit's, or
merge. Keep the owner's sections; add the missing ones. Delete the proposed file only after the owner agrees. If the project
uses husky, add the checks to its hooks instead of switching hooks.

## 6. Finish

1. Fill gaps in "Project facts" from the real commands. Never invent a command. Save the session-notes answer with
   `node "${CLAUDE_PLUGIN_ROOT}/scripts/settings.mjs" set session-notes <local|tracked> --apply` (no answer: `local`), and
   say that `/catkit:settings` changes this and every other setting.
2. Ask, then run `node scripts/setup-hooks.mjs` (not for husky projects). Tell the owner if gitleaks is missing.
3. Prove it: the project's checks run; a commit message `update stuff` is refused by `node scripts/git-rules.mjs --title`.
4. Give the owner the list only they can do, in this order:
   - GitHub, Settings, Advanced Security: enable Dependency graph, Dependabot alerts, Secret Protection and Push protection.
   - Push, open a pull request and wait for CI to be green.
   - Then Settings, Rules, Rulesets, new branch ruleset for the default branch: **Active**; restrict deletions; block force
     pushes; require a pull request (0 approvals); require status checks and **add `ci-required` to the list**; save.
   - Spending caps for each outside service, and for Claude usage.
   - Optionally, in this project: `claude plugin marketplace add Rekt-Cat/CatKit --scope project`.
5. Nothing is committed: list the files to stage and draft the commit message.

Say what was not verified. The Unity and Android CI templates have not been tried on real projects.
