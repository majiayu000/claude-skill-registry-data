---
name: extract-claims
description: "Lists every result of a paper to be checked (table cells, coefficients, standard errors, statistics, headline sentences) with location, value and precision, in a replication ledger."
---
<!-- Generated from .claude/skills/extract-claims/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /extract-claims — Extract Claims

**Category:** Paper Replication · **Primary agent:** `paper-claims-extractor`

Lists every result of a paper to be checked (table cells, coefficients, standard errors, statistics, headline sentences) with location, value and precision, in a replication ledger.

Arguments: whatever the user wrote after the command name.

## Purpose
Build `replication.json`: the paper's details and the claims, with headline claims marked.

**Use it when** starting a replication.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The paper
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `paper-claims-extractor` — Reads a paper and lists every result to be checked (table cells, coefficients, standard errors, statistics, headline sentences) with location, reported value and precision, in the replication ledger (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. `python tools/replication.py init replication/<short>/replication.json`
2. `python tools/replication.py scan paper.pdf --out draft.json`; confirm each draft against the page
3. Add text-only numbers, figure values and headline sentences
4. `python tools/replication.py check replication.json`

## Checkpoints with the user
- Review the claims list and the headline marks

## Common pitfalls
- Trusting PDF extraction for signs and decimals

## Output
`replication/<short>/replication.json`

Paper details and claims.

## Gate / verdict
- Every claim has a location and the value as printed
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/find-replication-package`
