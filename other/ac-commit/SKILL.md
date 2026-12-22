---
name: ac-commit
description: Split changes into atomic commits, preflight and push. Pass --no-push when only a commit was asked. Use when committing, rebasing, squashing, cherry-picking or tracing history; GitHub issues and PRs are ac-github-cli.
---

# Commit

Commit the working tree as atomic commits in the repo's own style, then push.

## Phase 0: Read the request

- `--skip-preflight` in the request skips Phase 2. `--no-push` skips the push in Phase 5.
- Commit mode is the default: follow Phases 1 to 5.
- Rebase, squash, autosquash, reorder, split a commit, cherry-pick or branch update: work with plain git, for example `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash <base>` or `git cherry-pick`. History questions (when was X added, who changed this): use `git log -S<text>`, `git log -L`, `git blame`, `git bisect`. Never rewrite pushed history unless the user asked for it, because others may have based work on it.
- Other words in the request are a free-form note. When they name files or one unit of work, plan only those.

## Phase 1: Context

Run these with `execute_bash` before anything else; they are the whole git picture:

```bash
git branch --show-current
git status --short
git diff --staged --stat
git diff --stat
git log --oneline -30
git rev-parse --abbrev-ref @{upstream} 2>/dev/null || echo NO_UPSTREAM
git log --oneline @{upstream}..HEAD 2>/dev/null || echo NO_BASE
```

A clean status means stop with `Nothing to commit. Working tree clean.`

## Phase 2: Preflight (skip when `--skip-preflight`)

Catch breakage before writing history.

1. Find the typecheck, test and lint commands in `CLAUDE.md` and `CLAUDE.local.md` (sections named commands, scripts or Build / Test / Lint), else the `package.json` scripts block. Use the project's own commands, not generic guesses.
2. Run typecheck, then tests, then lint with `execute_bash`.
3. On a failure, stop: print which step failed and the first 30 lines of its output, stage nothing, commit nothing. The user fixes it and asks again.
4. No commands found: print `Preflight: no commands found in CLAUDE.md or package.json; skipping.` and continue.

## Phase 3: Style and plan

**Style.** Classify the 30 subjects from Phase 1:

| Style | Pattern | Example |
|---|---|---|
| `SEMANTIC` | `feat`, `fix`, `chore`, `refactor`, `docs`, `test`, `ci`, `style`, `perf` or `build`, optional `(scope)`, then `:` | `feat: add login` |
| `PLAIN` | description with no prefix, more than 3 words | `Add login page to the web app` |
| `SENTENCE` | full past-tense sentence | `Implemented the new login flow` |
| `SHORT` | 1 to 3 words | `format` |

Count each subject once, then take the first that holds: `SEMANTIC` 15 or more of 30, `SENTENCE` 15 or more, `PLAIN` 15 or more, `SHORT` 10 or more, else `PLAIN`. Print one line: `Style: SEMANTIC (22 of 30), e.g. "feat(auth): add token refresh"`.

**Atomic units.** One commit per unit that can be reviewed and reverted alone: a function with its test, a migration with the model change that needs it. File count is a hint, not the rule: a rename across callers is one unit in many files, and two files can be two units. Different directories, component types (model, service, view) or concerns (UI, logic, config, test) usually mean separate units; keep files together only when splitting would leave a commit that does not build or cannot be reverted alone. A commit holding two units is a planning bug; split it.

Tests go in the same commit as their implementation (`test_*.py` with `*.py`, `*.test.ts` and `*.spec.ts` with `*.ts`, `tests/*.py` with `src/*.py`).

**Plan.** Print it before any `git commit`:

```
COMMIT PLAN: N files, K commits
1. <message in the detected style>
   - path/a.py
   - path/a_test.py    together because: implementation and its test
2. <message>
   - path/b.py
```

Order by dependency, lowest first: utilities and types, models, services, endpoints, configuration. Before executing, check that each commit is one unit, every multi-file commit has its "together because" line, every message matches the style and tests are paired. Replan on any miss.

## Phase 4: Commit

Stay on the current branch and keep the git identity exactly as `git config` has it: no `-c user.name`, `-c user.email` or `--author`, and no `Co-Authored-By` or `Signed-off-by` trailer, so history shows the real author.

Per commit, in plan order:

```bash
git add <files>
git diff --staged --stat
git commit -m "<message>"
```

A change that completes a commit not yet pushed (its hash is in the unpushed list, and the branch is not `main` or `master`) may use `git commit --fixup=<hash>`; after all fixups run one `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash <base>`, where `<base>` is the upstream or the merge base with `main` or `master`. A pushed commit is never a fixup target, because that rewrites published history.

Verify with `git status --short` and `git log --oneline <base>..HEAD`.

## Phase 5: Push and report

Skip the push when `--no-push` was given or Phase 1 printed `NO_UPSTREAM`.

1. On `main` or `master`, ask first: load the tool with `load_resource` id `tool::ac::ask`, then call it with `tool_call` in a later response. Ask "Current branch is `<branch>`. Push directly?" with the answers Push and Skip push. When it returns no answer, ask the same in plain text and end the turn.
2. Run `git push`. Never use plain `--force`.
3. A rejected push (non-fast-forward) stops the run: print `git log <upstream>..HEAD` and `git log HEAD..<upstream>` and let the user decide.

Then one report block:

```
## Commit Complete

Branch: <name> [<upstream> | local-only]
Style: <SEMANTIC | PLAIN | SENTENCE | SHORT>
Commits created: <N>
  <hash> <message>
Push: <pushed to <remote>/<branch> | skipped (no upstream) | skipped (--no-push) | skipped (user declined)>
Preflight: <PASS | SKIPPED | NOT CONFIGURED>
```

A conflict during an autosquash means the tree changed under it: print `git status`, run `git rebase --abort` and tell the user.
