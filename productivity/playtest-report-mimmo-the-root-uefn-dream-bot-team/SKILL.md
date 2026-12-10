---
name: playtest-report
description: Turns raw playtest notes, recordings or observations into a structured UEFN report with per-step evidence, severity, affected principle, concrete fix and a proof step for the next run. Use after a playtest so findings survive into the task verdict.
---

# Playtest report

## Result

A report that a designer, coder and reviewer can all read the same way: what the player was asked to do, what actually happened, how serious it is, which principle or system is involved and how to verify the fix. It records quotes and hesitation without turning opinion into fact.

## When to use

- A playtest just ended and notes need to become actionable findings before memory fades.
- Several testers produced inconsistent notes that must be merged.
- A fix was applied and the same playtest must be re-run with a comparable report.

**When not to use:** running the playtest itself (use `playtester`), reading engine logs (use `uefn-logs`), or measuring FPS and memory (use `uefn-profiling`).

## Workflow

1. Record the build, island version, platform, language, number of testers and the exact step script used.
2. Keep raw observations separate from interpretation. Write the player's action or quote before naming a cause.
3. For each step, mark pass, partial, fail or not reached. "Not reached" is data, not a blank.
4. Add severity by player impact: blocks the loop, causes a wrong decision, adds friction or is cosmetic.
5. Link each finding to the system or principle involved: onboarding, balance, feel, readability, replication, UI or reward.
6. Write one concrete fix and one proof step per finding. A fix without a proof step stays a comment.
7. For multiplayer, note which client showed the behaviour and what the other client saw at the same moment.
8. Merge duplicate findings from different testers but keep each distinct quote as evidence.
9. Rank the top three findings for the next build. Leave the rest as follow-up, not as a silent backlog.
10. Re-run the unchanged script after the fix and append a new section; do not overwrite the first report.

## Errors (symptom, cause, remedy)

- **Report is a wall of adjectives:** interpretation was written before observation. Separate the two columns.
- **Two testers disagree with no resolution:** client and timing were not recorded. Re-run with synchronized notes.
- **Every finding is critical:** severity was not tied to player impact. Re-rank against the core loop.
- **Fix cannot be verified:** no proof step was written. Add a concrete action and expected result.
- **Second report cannot be compared:** script or build changed silently. Freeze both before re-running.

## See also

`playtester`, `game-design-review`, `soak-test`, `balance-check`, `uefn-logs`
