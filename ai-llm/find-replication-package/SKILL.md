---
name: find-replication-package
description: "Searches for the authors' code and data, records licenses and access, and lists what was searched and what was not."
---
<!-- Generated from .claude/skills/find-replication-package/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /find-replication-package — Find Replication Package

**Category:** Paper Replication · **Primary agent:** `replication-package-locator`

Searches for the authors' code and data, records licenses and access, and lists what was searched and what was not.

Arguments: whatever the user wrote after the command name.

## Purpose
Fill the `package` block of the ledger and map scripts to claims.

**Use it when** after the claims are listed.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The paper and its ledger
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `replication-package-locator` — Finds the authors' code and data (journal archives, openICPSR, Dataverse, Zenodo, GitHub, authors' pages), checks licenses and access, and lists what was searched and what was not (primary agent; coordinates the work)
- `data-reconstruction-specialist` — Rebuilds a paper's data set from public sources when the authors' data are missing

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Read data and code statements in the paper
2. Search journal archives, openICPSR, Dataverse, Zenodo, OSF, GitHub, authors' pages
3. Ask the person before downloading; record version, license and checksum
4. Map scripts to claims; if data are missing, plan the reconstruction

## Checkpoints with the user
- Approve each download

## Common pitfalls
- One search taken as proof that no package exists

## Output
`replication/<short>/package.md`

What was found, licenses, access, script-to-claim map, searched and not searched.

## Gate / verdict
- Both lists, searched and not searched, are filled
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/reproduce-results`
- `/reimplement-paper`
