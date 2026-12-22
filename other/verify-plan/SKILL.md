---
name: verify-plan
description: 'Checks one share of the plan of a BDK Change before execute - a group of parts against the code, the whole plan across its parts, or only the places a fix changed - and writes the remarks the plan judge rates. Use when a Change has plan parts and they should be checked before implementing, or when asked to check or verify a plan.'
argument-hint: "[change name] [--pass <N>] [--parts <id>,<id> | --cross | --recheck]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Write Glob Grep Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Verify plan

The block above says `BDK not configured: run /bdk:setup` or `BDK configuration invalid`: write nothing, pass that line on, stop.

A plan is verified in passes. In one pass, `/bdk:plan` starts several verifiers at the same time: one per verify group of parts that `bdk plan check` prints, each within `plan.verify.max-context-tokens`, and one that checks the whole plan across its parts. After a fix, one verifier checks only the places the fix changed. Each writes its remarks into the pass directory `plan/verify-<N>/`; the judge (`/bdk:judge-plan`) then rates every remark and writes the pass report `plan/verify-<N>.md` with the verdict. You write remarks, never the verdict of the plan.

## 0. Where you run

The check runs on a fresh context in the agent `bdk:verifier`, so it reads the plan as the implementers will.

- **You are not `bdk:verifier`** (the main thread, or any other agent): do not check the plan yourself. Start one agent with the `Agent` tool in the foreground (`run_in_background: false`): `subagent_type: "bdk:verifier"`, the prompt `Run the skill bdk:verify-plan with the arguments: <the arguments above>` (without a Change, say so and let it pick), `model` set to `models.verifier.model` and `effort` set to `models.verifier.effort`, each only when the configuration above sets it. Wait for it. Reply with its share, the report path and its remark IDs, and that `/bdk:judge-plan <change> --pass <N>` rates them, and stop.
- **You are `bdk:verifier`**: continue with step 1.

## 1. Find the plan and your share

- The Change is the first argument. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` holding `plan/parts/01.md`; several: name them and stop.
- No `.bdk/runs/<change>/plan/parts/*.md`: write nothing, reply that the plan is missing and `/bdk:plan-draft` writes it, stop.
- The pass `N` is the `--pass` argument. Without it, N is one more than the highest `plan/verify-<N>.md` (1 when none).
- Your share and your report, by the arguments:

| Arguments | Share | Report |
|---|---|---|
| `--parts 01,03` | those parts, each against the code: step 3 | `plan/verify-<N>/parts-01-03.md` |
| `--cross` | the whole plan across its parts: step 4 | `plan/verify-<N>/cross.md` |
| `--recheck` | only the places the last fix changed: step 5 | `plan/verify-<N>/recheck.md` |
| none of them | every part, then the whole plan: steps 3 and 4 | `plan/verify-<N>/all.md` |

Your report is new: its IDs start at `M1` and `S1`, and it has no `closed` key and no `input` key, whatever your agent instructions say about earlier reports. The judge carries the IDs from pass to pass.

Done when you know the Change, your share and your report path.

## 2. Read

Read, from `.bdk/runs/<change>/`, `issue.md` in full, `explore/index.md` and the explore files it lists that your share needs, `scope-log.md`, and `source/issue.md` when present. When `design/published.md` or `design/parent.md` names `parent: <parent>` (a sub-issue), also read `## Key decisions` of `.bdk/runs/<parent>/issue.md`. List every AC of `### Acceptance` under `## Proposal` that no `By: user` entry of the log dropped. List every scenario of `## Acceptance scenarios` as `Scenario: <name>`, the text of its `###` heading; without the section, or when it holds `None.`, there are none: each AC is owned by one part, which lists it under its `## Acceptance scenarios` (`- AC-2: <text>`) and names it in a `Verified by:` line (ADR-0038).

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" plan check .bdk/runs/<change>/plan/parts --issue .bdk/runs/<change>/issue.md` and keep its output: waves, verify groups and problems.

Then read the parts of your share: with `--parts`, only those parts; with `--cross` or none, every part; with `--recheck`, as step 5 says. A part outside your share is another verifier's: read it only for a fact your share needs (a signature an earlier part provides).

For each part of your share, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules for --stage plan --files <file> --files <file> ...` with the part's `files`, one `--files` per path, and keep the rules it prints for that part. A rule another part's files select does not hold for this part. Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr for --files <file> ...` the same way and keep the ADRs it prints for that part.

## 3. Check each part of the share

Go through every task of each part. Open the code each task names; do not take a claim of the plan on trust.

Put into **Must address** what makes an implementer build the wrong thing, fail or stop:

1. Every problem `bdk plan check` lists for a part of your share. Evidence: its output line.
2. A task without one of the lines `File:`, `Interface:`, `Verified by:`, or a `File:` path missing from the part's `files`.
3. A path, function, type or command the task names as existing that does not exist as named: a wrong name, a wrong signature, a wrong module. Evidence: the file and line of what does exist, or the search that found nothing.
4. A wrong marker of a present scenario. For each scenario the part lists, trace its WHEN through the code as it is before the Change to the output, comparing it with its THEN. A scenario the code already satisfies completely, listed without the suffix ` (behaviour present)`, is an item (the implementer would see its test pass before any code and may stop the part as a plan defect); a scenario listed with the suffix that the code does not satisfy completely, or only through what an earlier part builds, is an item. Evidence: the file and line of the code that satisfies it, or the search that found nothing. Also check that the `Verified by:` of a marked scenario ends `; it passes at its first run, the behaviour is present`.
5. The reference pattern under `## Pattern` does not fit: the code at `path:from-to` does not do what its sentence says, or is not a model for what the part builds (another kind of code, a different flow); a `BDK-DP-<n>` rule that `bdk rules for` did not print for the part; or a `New:` reason that does not hold, because code of the project already does what the part builds (name it: `path:from-to`). Evidence: the lines read, or the existing code.
6. A fact the part needs that only another part states: a signature from an earlier part, a source, a command. The implementer reads only its own part and the issue's scenarios and key decisions.
7. A `Verified by:` line that names commands by exclusion ("every test except ..."), or a command that spends money, needs credentials or reaches a shared or external system.
8. A part that breaks a rule selected for its files in step 2. Name the rule's id; evidence: the rule's sentence and the task or `files` that break it.
9. A task that contradicts an ADR kept for its part in step 2. Evidence: the ADR's id and sentence, and the task.
10. The part's section of `checklist.md`: missing; its `rule` rows not the rules selected for its files in step 2; a key decision the part carries out, or a task `Interface` other than `none`, without its `plan` item; a check a reader cannot answer yes or no from the code. Evidence: the row or the missing item.

Put into **Should consider** the rest: code written into a task, an unclear sentence, a part close to a limit.

Done when every task of the share is checked and every `Must address` item has its evidence.

## 4. Check the plan across its parts

Read every part, `checklist.md` and `plan/overview.md`, and run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run checklist <change>`; keep its problems. You check how the parts fit together and with the issue, not each task against the code: the group verifiers do that. Open code only to settle an item below.

Put into **Must address**:

1. Every problem `bdk plan check` lists that names no part, or several parts (`scenario-coverage`, `unknown-dependency`, `cycle`, `shared-file`), and every problem `bdk run checklist` lists. Evidence: its output line.
2. A scenario of the issue that no part names under `## Acceptance scenarios`, or that two parts name. Without scenarios, the same for each AC id. `bdk plan check` reports both as `scenario-coverage` (item 1).
3. A key decision of the issue (or, for a sub-issue, of its parent) that no task carries out.
4. A part that uses what another part creates (a function, a type, a file) without depending on it, directly or through other parts. Trace two or three concrete inputs through the tasks that change behaviour: the value one part produces must be what the next part reads, and a signature one part provides must be the one the other part states.
5. An interface the plan changes whose callers behave differently and no task covers them. Find the callers with Grep.
6. An AC of the list in step 2 that no part carries, through a scenario under `## Acceptance scenarios` that answers it or a task that names its id; or an AC a part narrows or changes with no `By: user` entry naming it (an entry `By: setting ...` or `By: needs-user` does not count). Evidence: the AC quoted and the parts searched.
7. A module-map or glossary bullet of `### Living documentation` (under `## Key decisions`, the parent's too) that no task makes, or whose task's part does not hold the doc in its `files`; a part that creates, moves or removes a module without the module-map task, so `bdk arch check` turns red in its wave.
8. A Change without a design (no design report, no `## Acceptance scenarios` and no `## Key decisions`): nobody checked its acceptance criteria and scenarios before you, so check them as the design verifier would. Each AC of `### Acceptance` stands in the acceptance criteria of `source/issue.md` word for word, and each acceptance item of the source is an AC, unless a log entry `By: user` changed or dropped it (intake copies them, ADR-0040): an AC reworded, merged, split, narrowed or added, and a source item left out, are items. Each section of `### Binding for the plan` is followed by the parts that touch what it names: a part that departs from one is an item. Each AC not dropped by such an entry is answered by a scenario when the issue has any, otherwise it is concrete enough for a test: an AC whose expected result a test cannot compare is an item, and so is a part's `Verified by:` line for an AC that gives no exact input and expected result. A scenario that cannot run as written (no concrete input, a THEN no test can compare, a step through internals a user never sees), or that adds behaviour no AC asks for, is an item. Evidence: the AC or scenario quoted, and the source line.
9. `plan/overview.md` missing, without its `## TL;DR` or `## Risks`, or saying what the parts do not do.

Put into **Should consider**: a cut with fewer waves (more than three waves needs a reason), a risk the overview leaves out.

Done when every item is checked and every `Must address` item has its evidence.

## 5. Check only the places a fix changed

Read the last pass report `plan/verify-<N-1>.md` and `plan/fixed-<N-1>.md`, which plan-draft wrote when it fixed that report. The places are the parts, tasks and checklist rows that file names for each `Must address` ID, and the places the report's items name. Read those places now, and nothing else of the plan but a fact they need.

- For each `Must address` ID of the last report: is it fixed at its place? List each fixed ID under `## Checked` (`M2 fixed: part 02 task 1 now names listEntries({ from, to })`). One not fixed goes into **Must address**, its text starting with that ID (`M2 not fixed: ...`), with evidence.
- Check what the fix changed at those places by the items of step 3 and, for a change of `depends-on`, a scenario's owner or a task moved to another part, by the items of step 4. A new problem there goes into **Must address** or **Should consider** as those steps say.
- Every problem `bdk plan check` lists goes into **Must address**, and every problem `bdk run checklist` lists for a part the fix touched: a fix may break the plan anywhere it touched. A checklist problem of a part the fix left alone was there for the last pass to name.

Name nothing outside those places: what the first pass did not remark on, a later pass leaves alone, and the judge rejects a remark outside the places. Done when every ID of the last report has its line.

## 6. Write the report

Write your report path of step 1 in the report body of your agent instructions: `verdict: fail` when `Must address` holds an item, `pass` otherwise, and no other frontmatter key. Every item names its place: `part 02 task 1`, `checklist.md row 01.T-2`, `plan/overview.md`. Under `## Checked`, name what holds, for example: `bdk plan check`: 2 parts, 2 waves, no problem; signatures of the named functions match the code; the patterns of parts 01 and 03 are the code they name.

Change no other file. Then return your share, the report path and the IDs in `Must address`.
