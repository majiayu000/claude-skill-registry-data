---
name: opencode-automations
license: Apache-2.0
description: Watch for something that happens later, such as a pull request merging, a release landing or a deploy finishing, with an OpenCode automation that checks in code and wakes the session only when something changes. Use when asked to check back, wait for, watch, remind or repeat something over minutes to days, before choosing between an automation, a background shell, a job or an Inbox routine.
compatibility: Designed for OpenCode 2 with the Code Mode `automation` namespace (create, list, pause, resume and delete). The routing table also names background shells, Code Mode jobs and Plannotator Inbox routines where they exist.
---

# OpenCode Automations

A `code` action runs Code Mode on each trigger with no model, so a check that finds nothing costs no tokens. The session wakes only when the script returns `send`. Prefer it to a `prompt` action, which runs the model on every trigger.

## Pick the tool

| Situation | Use |
| --- | --- |
| A command that runs until the thing ends (`gh run watch`, `dot pr watch`, a build) | A background shell, or `jobs.start` when it must outlive an OpenCode restart |
| A condition to check over hours or days, or on a schedule | An automation with a `code` action |
| Each run needs judgement or writing, such as a morning triage | An Inbox routine or a `prompt` action |
| A fixed command on a schedule, with no decision | An automation with a `shell` action |
| A connected MCP server can push the event | An automation with an `event` trigger, instead of polling |

## Write the check

1. Read only what decides the outcome, such as one `gh.pr_view` per pull request.
2. Return nothing while nothing has changed. Keep what you compare against in `state`, which comes back as `input.state` on the next run.
3. When it changes, return `{ send: { prompt }, done: true }`. Write the prompt so the woken session can act on it cold: what changed, what the user asked for, and the facts to re-check before acting (such as the head SHA that was tested). For a check that keeps watching, leave out `done` and update `state` so it doesn't send the same news twice.
4. Handle every ending, not only success: a pull request closed without merging, or a release that failed, should also send and stop.
5. Run the script once through `execute` with a stubbed `input` before creating it. A script that throws fails each run without waking anyone.
6. Set `expires` to match how long the wait could reasonably take, and pick an interval to match how quickly a reply matters. Hourly suits most pull request waits.

Keep the script read-only. Each tool it calls is approved once at creation and then runs unattended, so let the woken session make changes such as merging after it checks again. Only write from the script when the user asked for it to happen without them.

## After creating it

Tell the user what it watches, how often, when it expires and what happens when it fires, in the session's Inbox thread when there is one. Delete it with `automation.delete` once the work it watches is settled some other way.
