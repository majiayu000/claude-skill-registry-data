---
name: package-result
description: "Builds a deposit ready for a person to upload: paper, source, verification bundle, README, licences, .zenodo.json and checklist, after a privacy scrub and a fresh-copy run."
---
<!-- Generated from .claude/skills/package-result/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /package-result — Package Result

**Category:** Open Problems · **Primary agent:** `research-package-builder`

Builds a deposit ready for a person to upload: paper, source, verification bundle, README, licences, .zenodo.json and checklist, after a privacy scrub and a fresh-copy run.

Arguments: whatever the user wrote after the command name.

## Purpose
Package a finished result for the person to upload; the studio never uploads.

**Use it when** the referee report says 'ready to show to a human expert'.

**Do not use it when** the referee reading is not done.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - claims.json
   - numbers.json
   - paper/paper.tex
   - verification/
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `research-package-builder` — Builds a deposit ready for a person to upload (primary agent; coordinates the work)
- `numbers-consistency-auditor` — Checks that every number in a paper comes from one numbers file, that each sentence describes its number the way the program defined it, and that README expected outputs equal a real run

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. `python tools/package.py build <result> <out>`
2. Fix every finding at its source and rebuild
3. Hand CHECKLIST.md to the person
4. Record the person's yes with `opl.approve` before anything leaves the machine

## Checkpoints with the user
- The person reviews CHECKLIST.md

## Common pitfalls
- Local paths in logs
- Other people's data without a licence

## Output
the output folder

paper.pdf, source.zip, verification.zip, README.md, LICENSE.md, .zenodo.json, CHECKLIST.md, package_report.json.

## Gate / verdict
- package_report.json says ok: scrub clean, fresh run passes, numbers and wording clean
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/draft-letter`
