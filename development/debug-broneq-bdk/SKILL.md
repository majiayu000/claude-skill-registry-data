---
name: debug
description: 'Fixes a reported bug end to end - reproduces it and finds the root cause (diagnose-bug), publishes the fix Change on its issue, builds it test-first on its own branch and reviews it. Use when the user reports a bug, an error message, a traceback, steps to reproduce or unexpected behaviour and wants it fixed, or asks to debug something - also when the fix looks like one line: a reported symptom is diagnosed and fixed with a test, not edited directly.'
argument-hint: "[<bug report> | <issue> | <change>]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git status *) Bash(git symbolic-ref *) Bash(git rev-parse *) Bash(git branch *) Bash(git switch *) Bash(git log *) Read Write Glob Grep Skill Agent SendMessage ToolSearch
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Debug

Fix a reported bug the way any Change is built: reproduced and diagnosed first, then built test-first, then reviewed. You compose blocks and stages and publish the fix Change; you never do their work. Do not reproduce, read code for a cause, write or edit a test, code or the Change, write a commit message, or review anything yourself. The only files you write are `.bdk/runs/<change>/debug/result.md` and, for a tracker other than GitHub, the publication records (step 4). Ask no approval: the user asked for the fix by running `/bdk:debug` (ADR-0041). Run each command on its own, without `;`, `&&` or pipes.

The blocks and stages, each invoked with the Skill tool and followed to its end:

- **diagnose-bug** `<report> [--name <change>]`: reproduces the bug, finds the root cause, writes the fix Change (`issue.md` and `plan/parts/01.md` under `.bdk/runs/<change>/`, the issue created on the tracker when the report was not one) and `debug/diagnosis.md`.
- **execute** `<change>`: a `bdk:lead` builds the part (the reproduction test seen red, the fix, the test green, conform) and commits it; writes `execute/result.md`.
- **auto-review** `<change>`: review rounds of the fix Change, triage, fixes; writes `review/result.md`.

**A block's end is not the run's end.** `diagnose-bug` ends with its own reply, written for a user who ran it alone. Inside `/bdk:debug` that reply ends the block only: give it in a line or two at most, and go on with the next step in the same turn. Stop only where this skill says to stop.

`execute` and `auto-review` may start their lead in the background and end the turn; their result arrives as a notification. When it has arrived and the stage has replied, come back here and go on with the next step: the files say where you are.

Before each step, tell the user in one line what runs and what it writes, e.g. `Diagnosing: diagnose-bug writes .bdk/runs/fix-total-crash/debug/diagnosis.md`.

## 1. Check the configuration, the tree and the input

When the block above says `BDK not configured: run /bdk:setup` or that the configuration is invalid, stop: run nothing and reply with that line.

- **Input**: the argument, or the bug the user describes. When it names a directory `.bdk/runs/<name>/debug/` that exists, or a Change `fix-...` whose `debug/diagnosis.md` exists, this is a resumed run of that Change: go to step 2. Otherwise it is a bug report (text or an issue reference); a name the user gives the fix Change goes to `diagnose-bug` as `--name`. Without any report, ask what goes wrong and stop.
- **Tree**: for a new report, `git status --porcelain` must print nothing; the fix runs through `execute`, which needs a clean tree. Otherwise stop before anything runs: name the changed paths and ask the user to commit or stash them, then run `/bdk:debug` again.
- **Base**: `git symbolic-ref --short refs/remotes/origin/HEAD` without its `origin/` prefix; else `main`.

Done when you hold the report or the Change and the base.

## 2. Find where to start

`R` is `.bdk/runs/<change>/`. Take the first row that matches:

| # | Files | Start at |
|---|---|---|
| 1 | no `R/debug/diagnosis.md` | step 3 |
| 2 | `diagnosis.md` not `Status: ready` | step 3's outcome for that status |
| 3 | no `R/plan/published.md` | step 4 |
| 4 | `git branch --show-current` prints the base or nothing | step 5 |
| 5 | no `R/execute/result.md`, or it is not `Status: done` | step 6 |
| 6 | no `R/review/result.md` | step 7 |
| 7 | otherwise | step 8 |

A step whose file exists never runs again. Done when you know the step.

## 3. Diagnose

Run **diagnose-bug** with the report (and `--name <change>` when given). It may ask the user for a missing symptom; then stop as well, and `/bdk:debug` continues once answered. When it has replied, read the first lines of `R/debug/diagnosis.md` (the Change is its `Change:` line, or the name `diagnose-bug` reported) in the same turn:

- `Status: ready`: step 4, without ending your turn.
- `Status: not-reproduced`: stop. Reply that the bug did not reproduce, what was run (`debug/reproduction.md`), and what would help; nothing was changed.
- `Status: too-large`: stop. Reply with the root cause and that the fix Change holds the issue's proposal, the reproduction as AC-1 and the key decisions but needs the pipeline: `/bdk:design <change>`, then `/bdk:plan`, `/bdk:execute`, `/bdk:auto-review`.
- `Status: blocked` or no file: stop with its reason and `/bdk:debug <change>` to retry once the cause is known.

Done when the diagnosis is ready, or you stopped.

## 4. Publish

Read `R/debug/diagnosis.md` and the part `R/plan/parts/01.md` (its goal and tasks), and tell the user in a few lines what will be fixed: the root cause, the reproduction (AC-1 with its input and expected result), the part's tasks, and each `Related:` line of the diagnosis as not fixed by this Change. Ask nothing, and go on in the same turn.

Publish the fix Change on its issue: `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker sync --run <change> --publish plan`. In one write it adds `R/issue.md` as the `BDK design` comment and the part as the `BDK plan` comment, or edits them in place, never the issue's body, and writes `R/design/published.md` and `R/plan/published.md`, which carry the Change to execute.

- `env/comment-changed`: someone edited a BDK comment of the issue on the tracker. Stop: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker fetch <the issue's ref> --run <change>`, which takes the tracker's version and keeps the run's under `R/replaced/`, name both, and say that `/bdk:debug <change>` goes on with the tracker's version.
- `env/tracker-not-github`: publish both comments as `tracker.instructions` of the configuration say, then write `R/design/published.md` and `R/plan/published.md` as `/bdk:plan` says for that case (`comment`, the `input:` block of `bdk run inputs <change> --for design` and `--for plan`).
- Any other error: stop, quote it, and say that `/bdk:debug <change>` publishes again.

Done when `R/plan/published.md` exists, or you stopped.

## 5. Put the Change on its branch

1. `git branch --show-current`. When it prints the base or nothing, run `git switch -c <change>`: the fix's commits never land on the base. When that branch exists already, stop and name it: `/bdk:debug` runs on the fix's own branch then. On any other branch, stay: the fix belongs to that branch.
2. `git status --porcelain` must print nothing; otherwise stop and name what is left, since `execute` needs a clean tree. The fix Change itself is under the ignored `.bdk/runs/`.

Done when you are on the fix's branch and the tree is clean.

## 6. Build the fix

Run **execute** with `<change>`. Then read the first line of `R/execute/result.md`:

- `Status: done`: step 7.
- `Status: blocked` or no file: go to step 8 with `Status: blocked` and the blockers as `execute` reported them, with `/bdk:execute <change>` (or `/bdk:debug <change>`) to continue. A plan defect in the part means the diagnosis was wrong: name `diagnose-bug` and the part.

Done when the part is built, or you have the blocker.

## 7. Review the fix

Run **auto-review** with `<change>`. When it stops for triage (manual review gate) without a `R/review/result.md`, stop as well: `/bdk:debug <change>` continues once the findings are decided. Otherwise go to step 8.

Done when `R/review/result.md` exists, or you stopped for triage.

## 8. Write the result

Write `R/debug/result.md`, replacing an earlier one, from the files (Read and Grep, not from memory):

```markdown
Status: done

## Bug
- Report: tally total crashes after tally add 5
- Reproduction: debug/reproduction.md (tools.e2e cli)
- Root cause: bin/tally.js:15 `add` stores the text, so `total` sums strings

## Fix
- Test: AC-1 -> test/tally.test.js; red seen; green seen
- Changed files: bin/tally.js, test/tally.test.js
- Commits: 3f2c1a0 fix(tally): store parsed amounts

## Review
- Status: done
- Rounds: 1 (0 findings)

## Blockers
- None.

## Decisions taken without the user
- None.
```

- `Status: done` only when `execute/result.md` and `review/result.md` both read `Status: done`; else `Status: blocked`.
- `## Bug`: after `Root cause:`, one `- Related (not fixed): <text>` line per `Related:` line of `debug/diagnosis.md`, none when it has none.
- `## Fix`: the `## Acceptance tests` lines and `## Changed files` of `R/execute/part-01.md`; the commits from `git log --oneline <base>..HEAD`.
- `## Review`: the first line of `review/result.md` and its `## Rounds` lines.
- `## Blockers`: each with the command that continues it.
- `## Decisions taken without the user`: the lines under that heading in the part report, the execute result and the review result.
- An empty section holds `- None.`

Done when the result exists and its first line is the status.

## 9. Reply

Reply with the status line, the result path, the root cause in one line, each related defect as not fixed, the reproduction test and whether it was seen red then green, and the review outcome. On `Status: done` name the next step `/bdk:close <change>`, which checks the product against the issue, opens the pull request and closes the issue; on `Status: blocked` each blocker with its command. Never say the bug is fixed while the part or the review is blocked.
