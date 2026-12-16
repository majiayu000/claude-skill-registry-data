---
name: morning-briefing
description: 'The daily briefing for the human: progress, bottleneck, at most three decisions, plus what to do today. Use every morning, readable on a phone.'
---

# Morning briefing

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Recount the numbers per goal yourself (do not copy them from agent reports). Board status: call `ops/scripts/board-status.sh` on its own, without `bash` in front and without a pipe. Why: this way the permission from `.claude/settings.json` applies, also in cron runs.
2. **Push stalled work.** Tasks with status `neu` or `zur-pruefung` that only wait for an agent (not for the human): hand them to the subagent now, if this run is allowed to. Otherwise, under "Today for you", give the one sentence the human uses to start them, e.g. `kontrolle-review: check task 002`. Why: without cron no agent runs on its own. In testing, the first send waited for a review that never started.
3. Identify the one bottleneck that slows the most important goal the most right now.
4. Collect open questions from `ops/inbox/master/` and board status `wartet-auf-mensch`. Only hard stops remain. At most three.
5. Findings from `kontrolle-health` only if they put a goal at risk.
6. Take today from the newest `ergebnisse/wochenplan-*.md`. If there is none: suggest `/weekly-plan`.

## Format (nothing else)
```
Progress: <metric: baseline → today → target, review date>
Bottleneck: <one sentence>
Today for you: <from the weekly plan, with minutes, max. 3 points>
Decisions (max. 3):
1. <question, answerable with yes/no or a choice> · Recommendation: <...> · If no: <...>
```
If there are none: "No decision needed."

## Rules
- Bad numbers first and clearly.
- If nothing has been counted yet, say so in half a sentence ("nothing counted yet, first value Friday") instead of writing "unknown" on every line. Why: on day one in testing, the briefing was almost all "unknown" and did not help.
- Do not ask again what has already been answered.
- Under ten lines. Link the details.

Example of a finished result: `docs/beispiele/morgen-briefing.md`.
