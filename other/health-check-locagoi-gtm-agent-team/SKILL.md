---
name: health-check
description: 'Every two hours, check whether all agents and scheduled runs are working. Nudge stuck ones once, otherwise report with evidence.'
---

# Health check

> First `brain-read` (context). Last `brain-write` (result with source).

## Checklist
1. Scheduled runs: did they run? Is the log fresh? Errors? Implausible zeros?
2. Board: tasks `in-arbeit` without a change for 48 hours, handoffs without a response for 24 hours.
3. Daily targets from `firma/kennzahlen.md`: actual vs. target.
4. Inboxes: are files lying unprocessed for longer than a day?

## Act
- Healthy: one line in `ops/logs/health.log`. Nothing else.
- Stuck: nudge once (a file in the agent's inbox: task, what is stuck, since when).
- If it is still stuck afterwards or it is critical: finding to `ops/inbox/master/`, at most eight lines, each with what / evidence / proposal.
- Critical (sending stopped, duplicate sending, customer affected): additionally to the human right away.

Never repair, send or delete yourself.

Example of a finished result: `docs/beispiele/health-check.md`.
