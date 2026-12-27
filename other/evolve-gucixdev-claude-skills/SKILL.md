---
name: evolve
description: Tools, scripts and templates improve every time they are used - a failure is fixed at once when small (one file, 15 changed lines or fewer) or filed in issues.md with a repro and a seen count, a failure seen twice gets the check that would have caught it, a better way found while working goes into the template or the tool with a number in the commit. Includes scripts/evolve (issue, list, done, small). Use after a script or tool misbehaves, after finding a better way than the one in a template, when a step is repeated, on issues.md, znowu to samo, popraw narzedzie, ulepsz template, to sie psuje.
metadata:
  priority: "2"
  tags: "#automation #scripts #templates #workflow #quality #dev #maintenance #postmortem #domain-code"
  requires: "skill:automate-everything skill:rules ?skill:karpathy cmd:bash cmd:awk ?cmd:git"
  upstream: "his rule 2026-11-15; blameless postmortem practice (Google SRE book, chapter 15)"
---

# evolve

His rule (2026-11-15): tools and scripts are not finished when they work once; each use is a chance to leave them better
than found. Two triggers, one habit, one script (`scripts/evolve`). Every use of a tool ends with three questions: did
it fail, did I need a workaround, was there a shorter way?

## Always

- **Small fix now.** `evolve small` says it: one file and at most 15 changed lines (`EVOLVE_MAX_LINES` moves the limit) and
  a test can show it. Write the failing test first, fix, run the test, commit. Most failures are this size.
- **Large, risky, or in code with his uncommitted changes: file it and go on.** `evolve issue TOOL "what" -r "repro" -x EXIT`
  writes one line to `issues.md`. No half fixes.
- **Twice is a missing check.** `evolve issue` says "seen before" (exit 3) and counts it. The second time the fix includes the
  test or `check` step that would have caught it (the two recurring bug classes in fez are the model).
- **A wrapper that hides the failure is the bug**: `|| true`, `2>/dev/null` on the thing that failed.
- **Better way found while working**: general, it goes into the template it came from (a new template only when the pattern
  was used twice); specific, it fixes the tool in the same round. Never silently: the commit says what got better, with a
  number when it is speed, size, lines or steps.
- **Only his own tools and my own scripts.** A third-party flaw gets a workaround in the wrapper and an issue line, not a
  patch in its source. Nothing is deleted: the old version stays in git or goes to the trash. One improvement per round.

<!-- digest -->

## What I found, what I do

| finding | action | where |
|---|---|---|
| wrong output or crash, one file, 15 lines or fewer | failing test, fix, commit | the tool |
| the same failure a second time | the check that catches the class, then the fix | `check` step or test |
| failure in large, risky or his dirty code | `evolve issue`, carry on | `issues.md` |
| manual workaround needed every time | make it a flag or a step of the tool | the tool (`automate-everything`) |
| a shorter or faster way than the template | put it in the template, measured | the template (`references/promote.md`) |
| the failure cost an hour or touched his data | a short blameless note | `references/postmortem.md` |
| third-party program flaw | workaround in the wrapper, issue line | wrapper, `issues.md` |

## Measuring "better"

A change is an improvement when a number moved: wall time (`code (bench)`), size or lines, manual steps removed, exit code
now correct, failures per run. The commit carries the before and after ("fez list: 3 steps to 1; test added"). A change with
no number is a rewrite and is its own todo line.

## `issues.md`

Format: `## Open` lines `- DATE tool: what (exit N) | repro: ... | seen K`, then `## Done` with `-> fixed DATE in COMMIT`.
`evolve list` shows the open ones, most seen first (the number it prints is the one for `evolve done N COMMIT`). The
file lives at the git root of the tool; his rule for todo files holds: open first, finished at the bottom, not deleted.

## Parts

- [fix-or-file](references/fix-or-file.md) - the small-fix rule with its numbers, the failing-test-first habit, triage by seen count.
- [promote](references/promote.md) - when and how a better way becomes part of a template.
- [postmortem](references/postmortem.md) - the short blameless note, and when it is worth writing.
