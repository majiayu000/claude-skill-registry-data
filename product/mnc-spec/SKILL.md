---
name: mnc-spec
description: 'Write a product spec before building: problem, users, user stories with acceptance criteria, non-goals and the smallest slice that can ship. Saved to .mnc/evidence/spec.md. Use for new features or unclear requests.'
---

# Write the spec

> Department: **Strategy and product** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Problem: one paragraph. Who has it, how often, what it costs them now.
2. Users: the one or two kinds of user this is for.
3. User stories, each with acceptance criteria a test can check:
   ```md
   As a <user>, I want <action>, so that <outcome>.
   - Given <state>, when <action>, then <result>.
   ```
4. Non-goals: what this release will not do.
5. Smallest shippable slice: the first version that is useful on its own.
6. Open questions: only ones the repo and the user's past answers cannot settle.
7. Save to `.mnc/evidence/spec.md`. In medium and hardcore mode, ask the user to confirm the acceptance criteria before design starts.

## Rules

- Acceptance criteria become tests in `mnc-test-suite`. Write them so they can.
- If the spec grows past one screen, the slice is too big. Cut it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event strategy plan "spec written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
