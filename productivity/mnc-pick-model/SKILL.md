---
name: mnc-pick-model
description: 'Choose which model and thinking level to use for each phase of a task, by cost, context size and difficulty. Use when the user has several models (Gemini 4 Neon or Carbon, DeepSeek V4.1 Flash, Claude, GPT) or asks how to save cost.'
---

# Pick the model for each phase

> Department: **Front office** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Not every phase needs the strongest model. Planning and review need judgement; bulk edits and test writing need speed and a low price.

## Procedure

1. List the models the user can actually use in this agent. Ask once if you cannot tell, then remember it in `.mnc/memory/user.md`.
2. Suggest one model per phase using the guide below, with the reason in a few words.
3. Check current prices on the provider's own pricing page before you quote a cost. Prices change.

## Guide

| Phase | Needs | Good fit |
|---|---|---|
| plan, design, review, security | judgement, long context | the strongest model available, high thinking level |
| research | long context, citations | a long-context model with web search |
| build (bulk), tests | speed, low cost | a fast model (for example DeepSeek V4.1 Flash or a lighter Gemini tier) |
| debugging a hard failure | deep reasoning | the strongest model, high thinking level |

## Rules

- Never switch models silently. Say which model runs which phase.
- If a weaker model fails the same gate twice, move that phase up one tier.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event front-office plan "models picked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
