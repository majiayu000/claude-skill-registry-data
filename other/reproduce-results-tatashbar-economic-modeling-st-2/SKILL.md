---
name: reproduce-results
description: "Reruns the authors' code on their data in a clean environment and adds each reproduced number to the ledger with the environment and every manual step."
---
<!-- Generated from .claude/skills/reproduce-results/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /reproduce-results — Reproduce Results

**Category:** Paper Replication · **Primary agent:** `computational-reproduction-specialist`

Reruns the authors' code on their data in a clean environment and adds each reproduced number to the ledger with the environment and every manual step.

Arguments: whatever the user wrote after the command name.

## Purpose
Find out whether the authors' package produces the paper's numbers.

**Use it when** a replication package exists.

**Do not use it when** there is no package (`/reimplement-paper`).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The replication package
   - The ledger
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `computational-reproduction-specialist` — Reruns the authors' code on their data in a clean environment (Stata, R, MATLAB, Dynare, Python, Julia, EViews) and records each reproduced number, the environment and every manual step (primary agent; coordinates the work)
- `reproducibility-engineer` — see its agent file

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Build a clean environment; record versions
2. Run unchanged; record errors and manual steps
3. Map outputs to claims; add `reproduction` attempts
4. If changes were needed, run both versions and record the cause

## Checkpoints with the user
- Review manual steps and changes

## Common pitfalls
- Running on a machine with the authors' setup
- Silent fixes

## Output
`replication/<short>/reproduction/`

Logs, outputs and the attempts in the ledger.

## Gate / verdict
- Every attempt has its environment
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/reanalyze-robustness`
- `/assess-replication`
