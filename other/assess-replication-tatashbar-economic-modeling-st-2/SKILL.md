---
name: assess-replication
description: "Compares every attempt with the original from the ledger alone and reports how far and by how much results hold: status words, relative differences, ratios, intervals and robustness counts."
---
<!-- Generated from .claude/skills/assess-replication/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /assess-replication — Assess Replication

**Category:** Paper Replication · **Primary agent:** `replication-assessment-specialist`

Compares every attempt with the original from the ledger alone and reports how far and by how much results hold: status words, relative differences, ratios, intervals and robustness counts.

Arguments: whatever the user wrote after the command name.

## Purpose
Answer the two questions of the replication with numbers computed by the tool.

**Use it when** attempts are in the ledger.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - `replication.json` with attempts
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `replication-assessment-specialist` — Judges how far and by how much results hold (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. `python tools/replication.py check replication.json`
2. `python tools/replication.py assess replication.json --out report.md --json assessment.json`
3. Check that every gap has a cause
4. Write the extent-and-size summary

## Checkpoints with the user
- Review gaps and causes

## Common pitfalls
- Changes in significance read as failures
- Assessors judging their own attempts

## Output
`replication/<short>/assessment.json` and `report.md`

Per-claim comparisons, status counts, extent and size.

## Gate / verdict
- Every number comes from the tool
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/replication-report`
