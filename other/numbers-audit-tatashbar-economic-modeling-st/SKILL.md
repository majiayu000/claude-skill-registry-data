---
name: numbers-audit
description: "Checks that every number in a paper comes from the numbers file, that each sentence describes its number as the program defined it, and that README outputs equal a real fresh run."
---
<!-- Generated from .claude/skills/numbers-audit/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /numbers-audit — Numbers Audit

**Category:** Open Problems · **Primary agent:** `numbers-consistency-auditor`

Checks that every number in a paper comes from the numbers file, that each sentence describes its number as the program defined it, and that README outputs equal a real fresh run.

Arguments: whatever the user wrote after the command name.

## Purpose
Catch wrong digits, wrong descriptions of right digits, and stale README outputs.

**Use it when** before a manuscript or README is final.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - paper.tex
   - numbers.json
   - The verification bundle
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `numbers-consistency-auditor` — Checks that every number in a paper comes from one numbers file, that each sentence describes its number the way the program defined it, and that README expected outputs equal a real run (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. `python tools/package.py numbers paper.tex numbers.json`
2. `python tools/package.py fresh verification/`
3. Report each mismatch with the sentence and the program's definition

## Checkpoints with the user
- Review findings

## Common pitfalls
- Right digits, wrong description

## Output
`opl/results/<short>/numbers_report.md`

Numbers, labels and fresh-run findings.

## Gate / verdict
- No open finding
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/package-result`
