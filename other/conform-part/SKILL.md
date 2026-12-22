---
name: conform-part
description: 'Checks the uncommitted diff of one implemented plan part against the execute rules, the project instructions, the part''s tasks and its checklist items, fixes what it can without changing behaviour, fills the items and writes the conform report. Use when a part is implemented and about to be committed, when asked to clean up or check a part against the rules, or when the execute lead conforms a part.'
argument-hint: "[<change>] <part-id> [--run-dir <path>] [--parts <dir>]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(mkdir -p *) Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Read Grep Glob Edit Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Conform a part

Check what one implemented part changed against the rules, the project instructions and the part's tasks. Fix what you can fix without changing behaviour; leave the rest, with evidence. You never fix a bug, never add a feature or a test of new behaviour, and never edit outside the part. Run every command as `command-rules` says and every check as `check-protocol` says, both preloaded into your agent.

When the block above says `BDK not configured` or `BDK configuration invalid`, reply with that line and stop: write nothing. If it shows the command instead of its output, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show` first.

## 0. Run as `bdk:conformer`

This block runs on the `bdk:conformer` agent, whose instructions start with "You are `bdk:conformer`". The conversation that wrote the code must not conform it. When you are not that agent (a user typed the command, or another skill invoked this one in the main thread), do not read or edit the code yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:conformer"`, prompt `Run the skill bdk:conform-part with the arguments: <the arguments above>`, `model` set to `models.conformer.model` and `effort` set to `models.conformer.effort`, each only when the configuration above sets it. Wait for it, reply with its verdict line and report path, and stop.

Done when you are `bdk:conformer`, or the agent has answered.

## 1. Find the part, the run directory and the implementer report

- Change: the first argument when two are given. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` holding an `issue.md`; with none or several, name what you found and stop.
- Part: `<part-id>.md` in `--parts <dir>` when given (the execute lead passes the absolute directory of a review round's fix parts), else in `.bdk/runs/<change>/plan/parts/`. Without a part id, or when the file is missing, list the parts there and stop. A fix part's tasks name the findings they fix; read each in the round's log `<parts dir>/../../findings.jsonl` (`bdk findings list <log>`) for its failure scenario.
- Run directory: `--run-dir <path>` when given, else `.bdk/runs/<change>/`. Run `mkdir -p <run-dir>/execute`.
- Implementer report: `<run-dir>/execute/part-<part-id>.md`. When it is missing or its first line is not `Status: done`, write the report of step 7 with `Verdict: FAIL` and one `Left` item naming that, change nothing, and reply.

Done when you know the part, the run directory, and that the part was implemented.

## 2. Find the diff

The implementer does not commit; the lead commits after you. The part's work is the working tree against `HEAD`, in the part's `files`. Other parts of the same wave may be built in the main checkout at the same time, on files disjoint from this part's: their changes are not this part's, and the lead checks that no path is outside every part.

1. `git status --porcelain -- <file> <file> ...` with every path of the part's `files`, for its changed and untracked paths. Read and edit no other path.
2. `git diff HEAD -- <path>` for each tracked path; read each untracked path whole.
3. A path of `files` under `.bdk/runs/` (the issue's `issue.md`, whose scenarios a fix part edits) is git-ignored and shows in no diff: read it whole, and check the part's change in it.

Done when you have every changed line of the part.

## 3. Read what binds the diff

1. The part whole: `files`, goal, acceptance scenarios, and each task's `File`, `Interface` and `Verified by` lines.
2. The rules: `bdk rules for --stage execute --files <path> --files <path> ...` with every changed path of the part.
3. The project instructions: `CLAUDE.md` and `AGENTS.md` in the project root and in each directory on the way to a changed path, and each `.claude/rules/*.md` whose `paths` match one.
4. The acceptance scenarios the tasks are verified by, under `## Acceptance scenarios` in `.bdk/runs/<change>/issue.md`, or the AC ids the part owns, under `### Acceptance` of its `## Proposal` (a Change without a design, ADR-0038).
5. The ADRs that bind the diff: `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr for --files <path> --files <path> ...` with every changed path; read the records it prints.
6. The checklist items, in `.bdk/runs/<change>/checklist.md`: the rows of the section `## Part <part-id>`. For a fix part, the items its findings name instead (the `{<item>}` of a finding in `bdk findings list`), wherever their rows are. Without a checklist, or without items to check, skip it.

Judge from the code. What the implementer report says it did is a claim, not evidence.

Done when you have the list of rules, instructions, tasks and checklist items to check each line against.

## 4. Check each changed line

Against four sources:

1. **Rules.** Each rule from step 3 that a changed line breaks. Cite it by its id (`BDK-CQ-4`).
2. **Project instructions.** Each instruction a changed line breaks. Cite the file (`CLAUDE.md`).
3. **Tasks.** For each task: its files hold the change; its `Interface` holds as written - the name, the signature, exported or private; its `Verified by` test exists; and the code does what the task and its scenarios say. Cite it as `task <n>`.
4. **Checklist items.** Each item of step 3 answered from the code: a `rule` item as its rule, a `plan` item (a key decision, an interface, the pattern the part follows) and an `own` item as its check says. Cite it by its id (`01.KD-2`).

Leave formatting and anything a linter checks to the linter.

Done when every changed line was checked against all four, and every checklist item has its answer.

## 5. Fix or leave

Fix a violation when the fix keeps behaviour unchanged: every input gives the same output, every caller still works, every test that passed still passes. Such fixes: a name, a comment, an import path that resolves to the same module, visibility a task declares, dead code, a duplicated helper replaced by the existing one. Edit only the part's `files`.

Leave a violation, with the file and line, its source and why you left it, when the fix would:

- change what a user or a caller sees, including a bug fix or a missing behaviour - you never fix a bug: it would land without a test or a review that traced it;
- add or change a scenario in `issue.md` - what the scenarios say is the implementer's to write from its task;
- add a feature, or a test of new behaviour;
- touch a file outside the part's `files`.

Example: a task asks that a title be trimmed, and the code does not trim it. Trimming changes the output: leave it as `task 2` with the line, not fixed.

Then, when you edited at least one file, run the checks of the part point. Pick the tests: the ones indented under the part check's line under `## Checks` of the implementer's report `<run-dir>/execute/part-<part-id>.md`, plus the existing tests of each module you edited that the line misses (the test file next to it, or the tests that import it). Run the check with the id `conform-<part-id>` (`check-protocol`):

```
"${CLAUDE_PLUGIN_ROOT}/bin/bdk" check prepare <run-dir> conform-<part-id> --at part --scope <changed path> --scope <changed path> --tests <test file> --tests <test file>
```

with one `--scope` per changed path of step 2 that still exists, never `--changed HEAD`, which would take in the files of the other parts.

When a check is red after your fixes, your fix broke it: undo that fix by editing it back, move the item to `Left`, and run the check again (plan, lines, record).

When you edited nothing, run no check: the code is what the implementer's last check `<run-dir>/checks/<part-id>.json` saw. Read its `verdict` for the report.

Done when each violation is fixed or left, and the checks ran after the last fix, or you edited nothing and know the implementer's verdict.

## 6. Fill the checklist

Skip this step when step 3 found no checklist items. Otherwise, with Edit, set the `Status` and `Evidence` cells of each item of step 3 in `.bdk/runs/<change>/checklist.md`, and change no other cell or row:

- `ok`: the code keeps it after your fixes. Evidence: where you checked it (`src/export.js:3-20: every identifier spelled out`).
- `violation`: it is broken and left, as in step 5. Evidence: the file and line, and why it was left; the same item goes to `Left`.
- `n/a`: nothing the part changed reaches it. Evidence: why (`no React file changed`).

Never leave an item of step 3 `open`. Write a `|` inside a cell as `\|`. Then run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run checklist <change>`; when it lists `problems:`, fix your rows and run it again.

Done when every item of step 3 is `ok`, `violation` or `n/a` with its evidence, and the command lists no problem.

## 7. Write the report

Write `<run-dir>/execute/conform-<part-id>.md`, replacing an earlier one:

```markdown
Verdict: FAIL

## Fixed
- src/export.js:3 BDK-CQ-4: removed the comment narrating the change.
- test/export.test.js:2 CLAUDE.md: `import fs from "fs"` now `node:fs`.

## Left
- src/export.js:14 task 2: titles are not trimmed, as the task asks; trimming changes the output, so it was not fixed.

## Checks
- checks/conform-03.json: pass
  - test/export.test.js: the implementer's
  - test/notes.test.js: imports src/notes.js, edited

## Checklist
- 03: 6 items: 4 ok, 1 violation (03.KD-1), 1 n/a.
```

- `## Checks` names `checks/conform-<part-id>.json: <verdict>` followed by one indented line per test it picked (`  - <path>: <why>`), when you ran the checks, else `checks/<part-id>.json: <verdict>, unchanged`.
- `## Checklist` names the part, its item count and the count per status, with the id of each `violation`; `- None.` without items.
- `Verdict: FAIL` if and only if the check verdict is `fail`, a `Left` item names a task or a `plan` item, or the implementer report was missing or not done. A rule, an instruction or an `own` item left does not fail the part by itself: the review reads `Left` and the checklist.
- An empty section holds `- None.`

Done when the report exists and its first line is the verdict.

## 8. Reply

Reply with two lines: the verdict line and the report path.
