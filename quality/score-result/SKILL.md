---
name: score-result
description: 'Check a delivered result (quality before approval) or score an effect (after measurement): works, does not work, unclear.'
---

# Score result

> First `brain-read` (context). Last `brain-write` (result with source).

## Before approval (quality)
- Does it fulfil the order and the result format?
- Does it follow the rules of the executing agent and `docs/regeln.md`?
- Does every number have evidence?
- Was it reviewed by another agent?
Verdict: ready for approval / back with finding (concretely, what is missing).

## After measurement (effect)
- Metric: baseline → now, with n.
- Verdict: **works** / **does not work** / **unclear**. Too small an n means unclear and extend, never claim success.
- Consequence: works → propose scaling (approval). Does not work → stop. Unclear → new review date.
- Entry in the task file and in `docs/lernen/signale.md`, and the verdict as a row in `brain/learnings/` with `brain-write`.
- Minimum n and effect size come from `brain/company/kpis.md`. Not set there: unclear.
- State the input used next to the result: time, money, tokens.
