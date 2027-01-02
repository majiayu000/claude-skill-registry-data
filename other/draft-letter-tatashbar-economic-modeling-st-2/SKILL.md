---
name: draft-letter
description: "Drafts short messages to the authors of a conjecture or of data used; addresses only from public sources, named; drafts only, never sent."
---
<!-- Generated from .claude/skills/draft-letter/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /draft-letter — Draft Letter

**Category:** Open Problems · **Primary agent:** `correspondence-drafter`

Drafts short messages to the authors of a conjecture or of data used; addresses only from public sources, named; drafts only, never sent.

Arguments: whatever the user wrote after the command name.

## Purpose
Prepare correspondence for the person to send.

**Use it when** the person wants authors told, or a reply has arrived.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The package or claims ledger
   - The public source of the address
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `correspondence-drafter` — Drafts short e-mails to the authors of a conjecture or of data used, with addresses only from public pages or the authors' papers (source named); drafts only, never sent; replies handled as corrections (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Find and record the address source
2. Draft from the claims ledger
3. Hand the draft to the person
4. Handle replies as corrections

## Checkpoints with the user
- The person reviews and sends

## Common pitfalls
- Guessed addresses
- Overstatement

## Output
`opl/results/<short>/letters/`

Draft messages with address sources.

## Gate / verdict
- Drafts only
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/package-result`
