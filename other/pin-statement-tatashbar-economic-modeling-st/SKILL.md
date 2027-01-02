---
name: pin-statement
description: "Writes the exact statement and domain, quotes the source definition next to each implementing program clause, and starts the claims ledger."
---
<!-- Generated from .claude/skills/pin-statement/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /pin-statement — Pin Statement

**Category:** Open Problems · **Primary agent:** `statement-keeper`

Writes the exact statement and domain, quotes the source definition next to each implementing program clause, and starts the claims ledger.

Arguments: whatever the user wrote after the command name.

## Purpose
Make sure every program and formal statement implements the notion the source means.

**Use it when** a problem has been chosen, or a program or the source has changed.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The source (version, page)
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `statement-keeper` — Writes the exact statement and its domain, pairs each sentence of the source definition with the program clause that implements it, and keeps what is established and what is not current (primary agent; coordinates the work)
- `lean-formalization-specialist` — Formalizes statements and proofs in Lean 4 (optional toolchain)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Quote the definition
2. Write statement and domain
3. Pair each source sentence with its implementing clauses
4. Add controls that separate the intended notion from its neighbours
5. Start claims.json

## Checkpoints with the user
- Approve the statement

## Common pitfalls
- Neighbouring notions (weak versus strong, open versus closed)

## Output
`opl/results/<short>/statement.md` and `claims.json`

The statement with the source-to-clause table; the claims ledger.

## Gate / verdict
- `python tools/claims.py check claims.json` passes
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/run-experiment`
- `/formalize-lean`
