---
name: scout-problems
description: "Extracts open problems from a field or a paper with exact source statements, status, best known bounds, reach and a first evidence milestone for each."
---
<!-- Generated from .claude/skills/scout-problems/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /scout-problems — Scout Problems

**Category:** Open Problems · **Primary agent:** `open-problem-scout`

Extracts open problems from a field or a paper with exact source statements, status, best known bounds, reach and a first evidence milestone for each.

Arguments: whatever the user wrote after the command name.

## Purpose
Produce a ranked candidate list of open problems with exact quotations, frontier tables and concrete sub-targets.

**Use it when** choosing what to work on.

**Do not use it when** the problem is already chosen (`/pin-statement`).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - A field, a survey, a problem list or a paper
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `open-problem-scout` — Finds open problems in a field or a paper (primary agent; coordinates the work)
- `priority-sweep-specialist` — Runs literature and priority sweeps (arXiv, OpenAlex, Semantic Scholar, Crossref, GitHub code, issues and pull requests, proof repositories) and lists what was searched and what was not

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Read the sources at their latest versions
2. Extract statements with page and quotation
3. Sweep each candidate (`/priority-sweep`)
4. Write frontier tables and sub-targets with first milestones

## Checkpoints with the user
- Review the candidate list and choose

## Common pitfalls
- Trusting a list's claim that a problem is open
- Percentages as odds

## Output
`opl/scouting/<topic>.md`

Candidates with quotations, frontier tables, sub-targets and milestones.

## Gate / verdict
- Every candidate has a quotation and a sweep
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/priority-sweep`
- `/pin-statement`
