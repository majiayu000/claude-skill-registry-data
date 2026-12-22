---
name: judge-plan
description: 'Rates every remark of one verification pass of a BDK plan as blocking, non-blocking or wrong against the code and the issue, and writes the pass report with its verdict, plan/verify-N.md. Use when the verifiers of a plan pass are done, when /bdk:plan judges a pass, or when asked to judge the remarks on a plan.'
argument-hint: "[change-name] [--pass <N>]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Grep Glob Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Judge a plan pass

The block above says `BDK not configured: run /bdk:setup` or `BDK configuration invalid`: write nothing, pass that line on, stop.

Verifiers find more than a plan needs fixed, and a fix of every remark starts the next pass on new remarks. You stop that circling: you rate every remark of one pass, and only the blocking ones go back to the planner. You look for no new problem and change no plan file; the one file you write is the pass report.

## 0. Run as `bdk:judge`

This block runs on the `bdk:judge` agent, whose instructions start with "You are the judge". When you are not that agent (a user typed the command in the main conversation), do not rate the remarks yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:judge"`, prompt `Run the skill bdk:judge-plan with the arguments: <the arguments above>`, `model` set to `models.judge.model` and `effort` set to `models.judge.effort`, each only when the configuration above sets it; wait for it, reply with its reply, and stop.

Done when you are `bdk:judge`, or the agent has answered.

## 1. Find the pass

The Change is the first argument; without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` holding `plan/parts/01.md`. The pass `N` is the `--pass` argument; without it, the highest `plan/verify-<N>/` directory that has no `plan/verify-<N>.md` beside it. Glob `plan/verify-<N>/*.md`: these are the remarks to rate. With no file there, write nothing and reply that the pass has no report.

Before you read the plan, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run inputs <change> --for plan` and keep its output, the `input:` block: it goes into your report's frontmatter as printed, so a later edit of the issue or a part makes the report stale.

Done when you know the pass and its reports.

## 2. Read

Read each report of the pass, the issue `.bdk/runs/<change>/issue.md`, every part, `checklist.md`, and the last pass report `plan/verify-<N-1>.md` when it exists. List every remark: each item of `## Must address` and `## Should consider` of each report, named by its file and ID (`parts-01-02 M1`, `cross S2`, `recheck M1`). The section a verifier put a remark in is its proposal, not your rating.

Done when you hold the list.

## 3. Rate each remark

For each remark, once: read the place it names in the plan and the code or issue line its evidence names. Then:

1. Does it hold? Open the file, find the symbol, read the signature, read the issue line. The remark holds only when the plan says what the remark quotes and the code or the issue disagrees with it as the evidence says. A guard, a signature or a sentence of the plan that already settles it makes it wrong.
2. Rate it:

| Rating | When |
|---|---|
| blocking | It holds, and an implementer who follows the plan would build the wrong thing, fail its tests, or stop the part: a path, function or signature that does not exist as named; a scenario or AC no part owns, or owned twice; a key decision, a binding or an AC no task carries out, or one a part changes; a wrong `(behaviour present)` marker; a dependency the plan leaves out; a fact a part needs that only another part states; a broken rule or ADR; a `shared-file` or any other problem `bdk plan check` or `bdk run checklist` prints; a pattern whose code does not exist or does something else; a checklist row the conformer cannot check |
| non-blocking | It holds, and the implementer still builds what the issue asks: wording, fewer waves possible, a part near its limit, a better pattern beside a fitting one, a missing `own` checklist item, a risk the overview leaves out |
| wrong | It does not hold; or it is outside the Change (code it does not touch, a wish no AC asks for); or it repeats another remark of the pass (name the remark it repeats, which keeps the rating); or, for a remark of `recheck.md`, it names a place outside the places `plan/fixed-<N-1>.md` and the last report name |

A rule or instruction violation alone is blocking only when the rule binds the part's files; a remark that would be blocking but does not hold is wrong, not non-blocking. When you hesitate between blocking and non-blocking, ask whether the implementer would notice and stop: then it is blocking.

Done when every remark has its rating and a reason of one sentence that cites the code, the issue line or the plan text it rests on.

## 4. Write the pass report

Write `.bdk/runs/<change>/plan/verify-<N>.md`:

```markdown
---
verdict: fail
closed: [M2]
input:
  issue.md: 3b18e512dba79e4c
  plan/parts/01.md: 77d0e2b1a9c4f310
---

## Must address
- M1 part 02 task 1 calls listEntries(range), but src/store.js:12 takes ({ from, to }). From: parts-01-02 M1.
  Evidence: src/store.js:12
  Why blocking: the implementer's call would not compile against the store.

## Should consider
- S1 part 01: parts 01 and 03 could share wave 1. From: cross S1.

## Rejected
- parts-01-02 M3: part 01 already depends on 02 (depends-on: ["02"]), so the order holds.

## Checked
- Reports rated: verify-2/parts-01-02.md, verify-2/cross.md; 4 remarks: 1 blocking, 1 non-blocking, 2 wrong.
```

- Frontmatter: `verdict` is `fail` when `## Must address` holds an item, `pass` otherwise; `input` the block of step 1 as printed; `closed` only when `plan/verify-<N-1>.md` exists. No other key: `/bdk:plan` and `bdk run status` read it.
- `## Must address`: the blocking remarks, each with its place and what is wrong, `From:` the remark it rates, its `Evidence:` line and `Why blocking:`. Two remarks on one problem are one item. IDs: read the last pass report; a blocking problem it already named keeps its `M` ID (a `recheck` remark `M2 not fixed` is `M2`), a new one gets the next unused number. `closed` lists the `M` IDs of the last report that are not in `## Must address` now.
- `## Should consider`: the non-blocking remarks, with `S` IDs kept the same way. After a recheck pass, also carry over every `Should consider` item of the last report unchanged: the recheck did not look at them, and the user reads them in the summary.
- `## Rejected`: each wrong remark, with the remark it rates and why it does not hold.
- `## Checked`: the reports you rated and the count per rating.
- An empty section holds `- None.`

Done when the report holds every remark of step 2 in one of its three sections.

## 5. Return

Return only the verdict (`verdict: pass` or `verdict: fail`), the report path, the IDs in `## Must address`, and the count of rejected remarks.
