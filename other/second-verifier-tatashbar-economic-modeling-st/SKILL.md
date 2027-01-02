---
name: second-verifier
description: "Has a separate agent write a second verifier from the definition only, in its own folder, without reading the first verifier."
---
<!-- Generated from .claude/skills/second-verifier/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /second-verifier — Second Verifier

**Category:** Open Problems · **Primary agent:** `independent-verifier`

Has a separate agent write a second verifier from the definition only, in its own folder, without reading the first verifier.

Arguments: whatever the user wrote after the command name.

## Purpose
Re-verify a computational claim independently, ideally by a different method.

**Use it when** a claim is to be called independently re-verified.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - statement.md
   - The instance and certificate formats
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `independent-verifier` — Writes a second verifier from the definition only, in its own folder, without reading the first verifier's programs, ideally by a different method (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Give the agent only the statement and the formats, and its own folder
2. Run on controls and certificates
3. Compare answers (not code) with the first verifier
4. Record what was read and what was not

## Checkpoints with the user
- Review disagreements

## Common pitfalls
- Shared code or structure

## Output
`opl/results/<short>/verify_b/`

Second verifier, README and comparison log.

## Gate / verdict
- Same answers on controls and certificates
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/referee-read`
