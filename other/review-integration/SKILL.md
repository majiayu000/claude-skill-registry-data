---
name: review-integration
description: 'Reviews a whole BDK Change top down after its group reviews - every scenario reached and proven by a test, behaviour no scenario names, the seams between plan parts - and logs each problem as a finding. Use when a review round or a user asks to check a Change or branch as a whole, whether it does what its spec says, or how its parts fit together.'
argument-hint: "[<round-dir>] [--base <ref>] [--workdir <path>] [--change <path>|none] [--intent <file>] [--with-spec-conformance]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git symbolic-ref *) Bash(git rev-parse *) Bash(git -C *) Bash(cd *) Read Grep Glob
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Review a Change as a whole

The group reviewers read the files of one group each. You read the Change from its intent down and find what no single group shows: a scenario the product does not reach, a scenario no test proves, and a contract one part changes that another part uses differently. Append each problem to the round's findings log. You change no file, run no test, linter or build, set no level and start no agent. Run each `bdk` call as the steps write it, as the whole Bash command: nothing before or after it (no `cd`, `;`, `&&`, `|` or `echo`), no shell variable, and no backtick, `$` or backslash in the text of `--summary`, `--evidence` and `--reason`, which the shell would read as a substitution. Another form is denied, and a denied call ends the block; the `--workdir` form below is the one exception. Read files with Read, Grep and Glob, not through Bash.

If the block above says "BDK not configured: run /bdk:setup", stop and pass that line on. If it shows the command instead of its output, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show` first.

## Another checkout, Change or intent

A caller that reviews code outside the working directory (`/bdk:pr-review` reviews a pull request in its own worktree) adds up to three inputs. Without them, skip this section.

- `--workdir <path>`: the checkout to review. Give every Read, Grep and Glob call on the code an absolute path under it; run git as `git -C <path> <command>` (the host refuses `cd` followed by `git`) and `bdk` as `cd <path> && "${CLAUDE_PLUGIN_ROOT}/bin/bdk" <command>`, one command per call. Never read the same paths in the working directory: that is another commit. The round directory and its log stay where the arguments say.
- `--change <dir>`: the Change's run directory, an absolute path holding its `issue.md` (`/bdk:pr-review` fetches the issue a pull request resolves into its own run directory), in place of `.bdk/runs/<change>/`. `--change none`: the range carries no Change.
- `--intent <file>`: what the author meant (a pull request's title, description and linked issues). Read it whole as the intent in step 2, next to the issue, or in its place when there is no Change.

## Beside the spec check

`--with-spec-conformance`: the caller runs `/bdk:spec-conformance` in the same round (`/bdk:review-round` does, on `bdk:verifier`). That check follows every scenario and AC of the issue from its entry point to its result, so you skip items 1 and 4 of step 3 and the AC list of step 2: the same trace twice costs a second pass of the slowest model and logs every scenario defect twice. You still read the scenarios, for items 2, 3 and 5. Without the flag (a user's request, `/bdk:pr-review`, which runs no spec check), do every item.

## 1. Find the round

With a round directory in the arguments or the request (`.bdk/runs/<change>/review/round-<N>/`), use it. Otherwise use the manual round: `.bdk/runs/manual/review/round-<N>/`, `N` the lowest number whose directory holds no `review.md`; when it holds no `groups.json`, record it with `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" git groups <base> --rounds .bdk/runs/manual/review --record <round-dir>` (add `--plan .bdk/runs/<change>/plan/parts` when one Change is found - the only directory under `.bdk/runs/` other than `pr-<N>/` holding an `issue.md` - and has plan parts; `<base>` is the `--base` given, else the branch `git symbolic-ref --short refs/remotes/origin/HEAD` names, else `main`).

Read `groups.json`: `range`, `anchor` and the `integration` group's files. An `anchor` of `kind` `round` makes this a fix round: it reviews only the fixes made since round `anchor.round`. The log is `<round-dir>/findings.jsonl`; run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" findings list <log>` and keep what the group reviews found, so you do not repeat it. In a fix round, also run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" findings list` on the log of every earlier round (`<round-dir>/../round-<k>/findings.jsonl`, `k` below this round's number) and keep those findings too: each already has a level and a decision, and raising it again would undo that decision. The Change is `.bdk/runs/<change>/`, `<change>` being the directory under `.bdk/runs/`.

Done when you know the range, the changed files, the findings so far, and the Change.

## 2. Read the intent

Read the Change's `issue.md` whole (`## Proposal` with its `### Intent` and `### Acceptance`, each scenario of `## Acceptance scenarios`, `## Key decisions`), `scope-log.md` and `source/issue.md` when present (find them with Glob, never with a Bash command), every file of `plan/parts/`, and the fix parts of earlier rounds (`.bdk/runs/<change>/review/round-*/fixes/parts/*.md`; their tasks name the findings they fix). Without a Change, the intent is the commit subjects of the range (`git log --format=%s <range>`) and what the user said.

A Change without a design has no scenarios (ADR-0038): each AC a part owns stands in for a scenario in the checks below, its input and expected result as the part's `Verified by:` line gives them.

Done when you have the list of scenarios, the list of AC (every AC of `### Acceptance` that no `By: user` entry of the log dropped; not with `--with-spec-conformance`), and for each part the contracts it creates or changes (its tasks' `Interface` lines).

## 3. Check scenarios, tests and seams

Read code to confirm or refute each item; do not review files line by line again.

In a fix round, check only the scenarios whose path from the entry point runs through a changed file, and the contracts a changed file defines or uses, each followed to all its users, inside the scope or not. Every other scenario was reviewed in an earlier round and its code did not change; skip it, and skip item 5 for files outside the scope.

Following a contract takes you into files outside the scope. Do not search them for problems, but a problem you see there on the way is still a problem of the Change: append it in step 4 like any other, unless a finding of this round or an earlier one already names it. A defect you saw and did not log never gets a level or a decision, so the stage can end `done` over it, or someone further on acts on a suspicion nobody judged. Start its evidence with `Outside the fix scope:`, so the judge and the user see why a round that reviewed a fix holds it.

1. **Scenario to product** (not with `--with-spec-conformance`). For each scenario, follow it as a user runs it: from the entry point (a command, a route, a page, a configuration key) through the code to the result. Take the scenario's own inputs and compute what the code returns or prints, value by value. A scenario whose result differs, or that no entry point reaches, is a finding.
2. **Scenario to test.** Each scenario has a test that would fail without it, at a level that proves it: a unit test with hand-built input does not prove what a command prints from a file. Name the scenario without such a test.
3. **Seams.** For each contract a part changes (an exported function or type, a field and its unit, empty and null values, sort order, an error or exit code, a configuration key, a file format, a command) find every user in the other parts and in the existing code, and check that both sides agree. Test data that one side builds by hand while the other side produces it is where a disagreement hides.
4. **Acceptance criteria** (not with `--with-spec-conformance`). Follow each AC of the list as a user checks it, from its entry point through the code, as a scenario. An AC the product does not meet, and one the code narrows or changes with no `By: user` entry of the log naming it, is a finding; its evidence names the AC id and quotes it. In a fix round, only the AC whose path runs through a changed file.
5. **Outside the plan.** Behaviour no part's tasks or the intent name; changed files no part lists (the `unplanned` group, when it holds code); a part whose files the range does not touch.

Done when every scenario and every changed contract has a verdict (with `--with-spec-conformance`, every scenario's test and every changed contract).

## 4. Append the findings

One call per problem that is not already in the log:

```
"${CLAUDE_PLUGIN_ROOT}/bin/bdk" findings add <log> --source review-integration --file <path> --line <n> --summary "<one line: what is wrong>" --evidence "<failure scenario>"
```

- `--evidence` is the failure scenario: the scenario's input, what the product gives and what the scenario says. For a seam, put the finding where the wrong assumption is, and name the other side in the evidence (`src/parse.js returns cents; src/report.js:14 formats them as currency units`).
- In a fix round, a problem in a file outside the fix scope (`groups.json` `files`) has evidence that starts with `Outside the fix scope:` (step 3), also when you reached it by following a contract from inside.
- `--line` is where the fix goes. One finding per problem.

Done when every problem has its line in the log.

## 5. Verify and return

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" findings list <log>` and check that each id you added is listed with the source `review-integration`. Return only: the number of findings you added, and their ids with summaries, one per line; "no findings" when there were none. Mention no problem that is not in the log: the caller acts on the log, and a problem only your reply names is one nobody levelled.
