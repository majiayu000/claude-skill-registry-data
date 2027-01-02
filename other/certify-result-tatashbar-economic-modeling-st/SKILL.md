---
name: certify-result
description: "Gives every computational claim a certificate and a short verifier; checks proof logs and exact LP certificates; runs controls and tamper tests."
---
<!-- Generated from .claude/skills/certify-result/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /certify-result — Certify Result

**Category:** Open Problems · **Primary agent:** `certificate-checker`

Gives every computational claim a certificate and a short verifier; checks proof logs and exact LP certificates; runs controls and tamper tests.

Arguments: whatever the user wrote after the command name.

## Purpose
Make each computational claim checkable without trusting the program that found it.

**Use it when** a computation will be reported.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The computation's output
   - statement.md
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `certificate-checker` — Gives every computational claim a certificate file and a short verifier (primary agent; coordinates the work)

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Define the certificate format and write the verifier
2. Check proof logs (`python tools/certify.py rup`) or LP certificates (`python tools/certify.py lp`)
3. Controls in both directions; tamper tests
4. Record the checker in claims.json

## Checkpoints with the user
- Review control and tamper results

## Common pitfalls
- Verifiers that call the solver

## Output
`opl/results/<short>/certificates/`

Certificates, verifier, logs.

## Gate / verdict
- Controls pass; tampered certificates rejected
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/second-verifier`
- `/referee-read`
