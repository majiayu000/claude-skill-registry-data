---
name: referee-read
description: "Reads a whole manuscript as an adversarial referee, answers the four questions for every result and ends with 'ready to show to a human expert' or numbered corrections."
---
<!-- Generated from .claude/skills/referee-read/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /referee-read — Referee Read

**Category:** Open Problems · **Primary agent:** `referee-reader`

Reads a whole manuscript as an adversarial referee, answers the four questions for every result and ends with 'ready to show to a human expert' or numbered corrections.

Arguments: whatever the user wrote after the command name.

## Purpose
Decide whether a manuscript can be shown to a human expert.

**Use it when** a manuscript or a revision is complete.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The manuscript
   - claims.json
   - numbers.json
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `referee-reader` — Reads a whole manuscript as an adversarial referee and ends with 'ready to show to a human expert' or a numbered list of corrections, answering the four questions for every result (primary agent; coordinates the work)
- `numbers-consistency-auditor` — Checks that every number in a paper comes from one numbers file, that each sentence describes its number the way the program defined it, and that README expected outputs equal a real run

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Read the whole manuscript
2. Answer the four questions per result
3. Check numbers, definitions, references and status sentences
4. Write the verdict

## Checkpoints with the user
- Review the corrections

## Common pitfalls
- Reading only what the authors point to

## Output
`opl/results/<short>/referee_report.md`

The report with the four answers per result and a verdict.

## Gate / verdict
- Verdict 'ready to show to a human expert' before packaging
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/numbers-audit`
- `/package-result`
