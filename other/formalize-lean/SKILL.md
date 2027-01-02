---
name: formalize-lean
description: "Formalizes a statement and its proof in Lean 4 (optional toolchain): statement first and audited, then proof, #print axioms, no native_decide unless stated."
---
<!-- Generated from .claude/skills/formalize-lean/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /formalize-lean — Formalize Lean

**Category:** Open Problems · **Primary agent:** `lean-formalization-specialist`

Formalizes a statement and its proof in Lean 4 (optional toolchain): statement first and audited, then proof, #print axioms, no native_decide unless stated.

Arguments: whatever the user wrote after the command name.

## Purpose
Machine-check a result where the toolchain is available.

**Use it when** a result should be machine-checked.

**Do not use it when** the toolchain is not installed (say so and stop).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - statement.md
   - The proof
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `lean-formalization-specialist` — Formalizes statements and proofs in Lean 4 (optional toolchain) (primary agent; coordinates the work)
- `statement-keeper` — Writes the exact statement and its domain, pairs each sentence of the source definition with the program clause that implements it, and keeps what is established and what is not current

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Formal statement; faithfulness audit
2. Proof; build; #print axioms
3. Record versions

## Checkpoints with the user
- Approve the formal statement before the proof

## Common pitfalls
- A formal statement easier than the intended one

## Output
`opl/results/<short>/lean/`

Statement, proof, build log, axioms report.

## Gate / verdict
- Build log and axioms report present
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/referee-read`
