---
name: mnc-brief
description: 'Turn a rough request into a brief with Goal, Context, Non-goals, Constraints, Done when and a proof command, saved to .mnc/evidence/brief.md. Use before any non-trivial task. Skip for one-line fixes.'
---

# Write the task brief

> Department: **Front office** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

A brief makes the goal checkable. Any model, strong or weak, does better with a clear goal, hard limits and a way to prove it is done.

## Procedure

1. Read the request. Search the repo for the files, errors and commands it mentions. Do not invent details.
2. Fill the template below and save it to `.mnc/evidence/brief.md`.
3. Show the brief to the user. Ask only about gaps that change the result and that the repo cannot answer. If no one can answer, write your assumption into the brief and continue.

## Template

```md
Goal: <the result, 1-2 sentences>

Context:
- Files / folders: <paths>
- Errors / links: <paste>

Non-goals:
- <what this task will not do>

Constraints:
- Do not touch: <paths, systems>
- Keep: <conventions, formats>
- You may decide: <choices you can make without asking>

Done when:
- <observable condition, with a number if possible>

Proof command: <the command that shows Done when is true>

Mode: <startup | fast | medium | hardcore>  (set by mnc-mode)
```

## Rules

- Describe the result, not the steps.
- "Done when" must be something a command or a person can check.
- If blocked later: change approach within scope, finish the rest, report the blocked part.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event front-office plan "brief written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
