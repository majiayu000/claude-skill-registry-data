---
name: reanalyze-robustness
description: "Tests how far results survive other reasonable choices and newer data, with the variants fixed before any is run, and adds every variant to the ledger."
---
<!-- Generated from .claude/skills/reanalyze-robustness/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /reanalyze-robustness — Reanalyze Robustness

**Category:** Paper Replication · **Primary agent:** `robustness-reanalysis-specialist`

Tests how far results survive other reasonable choices and newer data, with the variants fixed before any is run, and adds every variant to the ledger.

Arguments: whatever the user wrote after the command name.

## Purpose
Measure how much each claim depends on sample, estimator, controls, standard errors and data vintage.

**Use it when** a baseline is reproduced or reimplemented.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - A reproduced or reimplemented baseline
   - The ledger
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `robustness-reanalysis-specialist` — Tests how far results survive other reasonable choices and new data (primary agent; coordinates the work)
- `sensitivity-uncertainty-specialist` — see its agent file

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Write the list of variants with reasons; agree it with the person
2. Run all variants from the baseline code
3. Add `reanalysis` and `extension` attempts with labels
4. Optional: specification curve and multiple-testing adjustment

## Checkpoints with the user
- Approve the list of variants before running

## Common pitfalls
- Searching for the breaking variant
- Unreasonable variants

## Output
`replication/<short>/reanalysis/`

Variant code, results and the attempts in the ledger.

## Gate / verdict
- Variants fixed before results; all reported
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/assess-replication`
