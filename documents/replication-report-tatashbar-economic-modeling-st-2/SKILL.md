---
name: replication-report
description: "Writes the replication report (and, on request, a neutral draft letter to the authors) from the assessment: scope, extent, size, robustness, causes and what was not tested."
---
<!-- Generated from .claude/skills/replication-report/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /replication-report — Replication Report

**Category:** Paper Replication · **Primary agent:** `replication-report-writer`

Writes the replication report (and, on request, a neutral draft letter to the authors) from the assessment: scope, extent, size, robustness, causes and what was not tested.

Arguments: whatever the user wrote after the command name.

## Purpose
A report a reader can trust and the authors would recognize as fair.

**Use it when** the assessment is done.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - `assessment.json` and the ledger
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `replication-report-writer` — Writes the replication report and, if wanted, a neutral draft letter to the authors (primary agent; coordinates the work)
- `numbers-consistency-auditor` — see its agent file
- `correspondence-drafter` — see its agent file

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Start from the tool's report; add scope, causes and interpretation
2. `python tools/replication.py lint report.md`
3. Numbers checked against `assessment.json`
4. Optional draft letter to the authors

## Checkpoints with the user
- Review the report before anything is shared
- The person's explicit yes before any letter is sent

## Common pitfalls
- Overstated headlines
- No 'not tested' section

## Output
`replication/<short>/report.md`

The report; Word or PDF on request; an optional draft letter.

## Gate / verdict
- Lint passes; numbers traced; nothing sent without the person's yes
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/technical-note`
- `/policy-brief`
