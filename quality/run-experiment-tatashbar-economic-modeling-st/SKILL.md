---
name: run-experiment
description: "Runs enumeration, SAT, SMT or exact LP/MILP experiments on a pinned statement, rediscovering known records first; floating point proposes, never certifies."
---
<!-- Generated from .claude/skills/run-experiment/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /run-experiment — Run Experiment

**Category:** Open Problems · **Primary agent:** `exact-computation-specialist`

Runs enumeration, SAT, SMT or exact LP/MILP experiments on a pinned statement, rediscovering known records first; floating point proposes, never certifies.

Arguments: whatever the user wrote after the command name.

## Purpose
Produce evidence on a sub-target, with the domain of every result stated.

**Use it when** a statement is pinned and a computational sub-target is agreed.

**Do not use it when** the statement is not pinned yet.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - statement.md
   - Known records for small sizes
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `exact-computation-specialist` — Runs experiments on open problems (primary agent; coordinates the work)
- `statement-keeper` — Writes the exact statement and its domain, pairs each sentence of the source definition with the program clause that implements it, and keeps what is established and what is not current

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Brute force first, then the fast method
2. Validate the fast method against brute force
3. Rediscover known records
4. Search the open sizes; detach long jobs with checkpoints
5. Hand results to `/certify-result`

## Checkpoints with the user
- Review the validation before open sizes are searched

## Common pitfalls
- Silence reported as a theorem
- Floating-point bounds

## Output
`opl/results/<short>/scripts/` and logs

Scripts, logs, candidates, computation report with domains.

## Gate / verdict
- Known records rediscovered; encodings validated
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/certify-result`
- `/second-verifier`
