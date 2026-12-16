---
name: self-check
description: 'Before handover, an agent checks its own work against its rules and then has another agent review it. Also detects stalled tasks and pushes them.'
---

# Self-check

> First `brain-read` (context). Last `brain-write` (result with source).

## Before every handover (the executing agent)
1. Read the order again. Is the result format met?
2. Go through your own rules line by line. Fix every broken rule, do not justify it.
3. Every number: is it in `firma/belege.md` or in a dated data source?
4. Customer names, internal data, links in cold emails, invented details: remove them.
5. Status `zur-pruefung`, notify the reviewer named in the task (`ops/inbox/<pruefer>/`).

## As reviewer (another agent)
1. Same list, independently. Do not trust the report, look at the result yourself.
2. Verdict: pass / back with a concrete finding.
3. Sent back twice for the same thing: entry in `docs/lernen/signale.md`, and the agent's rule gets sharpened.

## Detecting stalls (every agent, when reading the board)
- Task `in-arbeit` with no change for 48 hours, or a handover with no response for 24 hours: nudge the owner once (file in their inbox).
- Still no movement: report to the master agent. It reassigns or escalates.
