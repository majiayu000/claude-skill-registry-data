---
name: mnc-mode
description: 'Pick the working mode for a task: startup (ship as soon as possible), fast, medium or hardcore. It decides which phases, gates and tools apply. Use right after the brief, or when the user asks to go faster or be stricter.'
---

# Pick the working mode

> Department: **Front office** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Different people and different tasks need different rigour. The mode makes that explicit, so the agent neither gold-plates a prototype nor rushes a payment system.

## The four modes

| Mode | For | Must do | Skips |
|---|---|---|---|
| startup | prototypes, demos, "as soon as possible" | brief in one paragraph, build, smoke test, ship | design docs, simulation, deep security |
| fast | normal feature work | dependency check, research the docs, LLD, contract first, code-graph check (edit or adapter), unit + regression tests | load, chaos, mutation tests |
| medium | shared code, user-facing releases | all of fast, plus e2e, accessibility, security scans, CI green, review | chaos, mutation tests |
| hardcore | payments, auth, data loss risk, public APIs | every phase and gate, load and chaos runs, mutation tests, threat model, rollback tested | nothing |

## Procedure

1. Read `.mnc/mode` if it exists (the workspace default) and `.mnc/memory/user.md` (the user's usual style).
2. Suggest a mode from the risk of the task:
   - touches auth, money, personal data, migrations or a public API: at least medium, suggest hardcore;
   - a throwaway prototype or spike: startup;
   - otherwise: fast.
3. Tell the user the mode and the one-line reason. They can override it.
4. Save it: `mnc mode <name>`. It writes `.mnc/mode`.
5. If the user overrides your suggestion twice the same way, note the pattern in `.mnc/memory/user.md` (for example "prefers fast for UI tweaks").

## Fast mode in detail

Fast is the default, and it is not careless. Before writing code:
1. Run `mnc-maintainer`: the latest versions of your dependencies, and whether they fit together.
2. Check the docs for the exact version you will use (`mnc-docs-version`).
3. Write a short LLD (`mnc-lld`): modules, interfaces, errors.
4. Write or update the contract first (`mnc-api-contract`).
5. Run `mnc-code-graph` on the files you will change. If a target has fan-in of 5 or more, sits in a cycle, or is a public API, add an adapter or extension point instead of editing it in place.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event front-office plan "mode set"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
