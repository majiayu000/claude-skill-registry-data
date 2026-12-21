---
name: observability
description: Add logs, metrics, error tracking and alerts that show whether a feature works for real users and why it fails. Use when shipping something that can fail in production, when a bug was hard to diagnose, or when alerts are missing or noisy.
metadata:
  stage: operate
---

# Observability

Start with the questions, not the tools:

- Does it work for users right now?
- If not, since when, for whom, and which part?

## Steps

1. **Look at what exists:** logger, error tracker, dashboards. Extend it. A new service or
   package needs the user's approval.
2. **Name the signals** for the feature: how often it is used, how often it fails, how long it
   takes. Add queue length or disk use where something can fill up.
3. **Log events, not prose.** Structured fields: event name, result, duration, ids, version.
   One id follows a request through every part.
   - `error`: someone must act. `warn`: unexpected but handled. `info`: important events.
4. **Catch errors at the edge** with their cause and context. Log each once, where it is
   handled.
5. **Protect people.** No passwords, tokens, full card or ID numbers, message contents or
   needless personal data. Desktop and mobile apps ask before sending anything.
6. **Alert on what users feel,** such as a failing checkout, not on every busy CPU. Each alert
   has a limit, an owner and a first step. An alert that nobody acts on is removed.
7. **Prove it.** Cause the failure locally or in staging, and find it using only the signals. If
   you cannot tell what happened, add what was missing.

Keep label values few. A user id as a metric label can be very expensive.

Small app or solo project: error tracking, one uptime check and structured logs are enough to
begin.

## Output

The signals added, an example of each, the alert rules, and the result of the failure test.
