---
name: ask-first
description: Use when starting a feature, bug fix, improvement, refactor, test, or docs change where intent, scope, or expected behavior isn't fully stated. Handles clarifying questions until you and the user share the same picture. Not for fully-specified asks or pure questions.
argument-hint: "[feature|bug|improvement|refactor|test|docs] - rough idea"
---

# Ask First

Turn a rough idea into a picture you and the user share before any work starts. Ask; never fill a gap with your own guess — a guess gets built into the result and costs rework.

1. Work out what it is: feature, bug, improvement, refactor, test, or docs. Infer from wording and code; don't ask.
2. Read the relevant code. Answer what the code answers; ask only what it can't.
3. Ask about every open gap, each with your recommended answer. Keep asking, round after round, until none remain.
4. Play back the agreed picture in a few lines. Start only after the user confirms it.

New gap mid-task → stop and ask.

## Gaps by type

Quick reference for where gaps usually hide, not a checklist to ask through:

- **Feature** — entry point, edge cases, what's out of scope, done-criteria.
- **Bug** — expected vs actual, repro steps, env/runtime state not visible in code. Don't state a root cause as fact; ask to confirm.
- **Improvement** — what's wrong with current behavior vs desired, what must stay unchanged.
- **Refactor** — target shape, boundary (files/modules), how unchanged behavior is verified.
- **Test** — target under test, level (unit/integration/e2e), key negative/edge cases, fixtures.
- **Docs** — audience, file location, source of truth, what's wrong or missing.
