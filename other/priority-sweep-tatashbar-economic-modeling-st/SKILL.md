---
name: priority-sweep
description: "Runs a literature and priority sweep and reports what was searched and what was not; never calls a result new."
---
<!-- Generated from .claude/skills/priority-sweep/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /priority-sweep — Priority Sweep

**Category:** Open Problems · **Primary agent:** `priority-sweep-specialist`

Runs a literature and priority sweep and reports what was searched and what was not; never calls a result new.

Arguments: whatever the user wrote after the command name.

## Purpose
Find earlier or competing public work on a result, with an explicit list of what was not searched.

**Use it when** before starting on a problem and before any claim.

**Do not use it when** never skip it before a claim.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - An arXiv number and distinctive phrases
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `priority-sweep-specialist` — Runs literature and priority sweeps (arXiv, OpenAlex, Semantic Scholar, Crossref, GitHub code, issues and pull requests, proof repositories) and lists what was searched and what was not (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Run `python tools/sweep.py <id> --phrase ... --out sweep.md --json sweep.json`
2. Open every hit that could be the same result
3. Add hand searches (authors' pages, problem collections) to the two tables
4. Record the sweep in claims.json

## Checkpoints with the user
- Review hits that could be the same result

## Common pitfalls
- Empty results from a renamed repository or a throttled API
- Stale sweeps

## Output
`opl/results/<short>/sweep.md`

SEARCHED and NOT SEARCHED tables, flags and date.

## Gate / verdict
- The verdict is at most 'not found in a bounded search', with the tables
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/pin-statement`
- `/scout-problems`
