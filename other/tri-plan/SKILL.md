---
name: tri-plan
description: "Plan a feature with three models: Claude drafts the plan, OpenAI Codex and Google Gemini each attack it against the codebase from two angles (is it right, would you let it run), Claude revises until both sign off, you approve, Claude builds, and /tri-review closes. Lets you pick the Codex and Gemini models first. Use when the user says 'tri plan', 'triple plan', 'plan with all three', or wants maximum scrutiny on a plan before code is written."
---

# Tri plan (Claude + Codex + Gemini)

Claude drives. Two rival models try to break the plan before any code exists,
and the finished change is reviewed by all three.

## Before step 0: read the shared files

Only this file is loaded for you. `<shared dir>` is the absolute path of
`<this skill's base directory>/../../crosscheck-shared`; write it out in full in every
command, because commands run from the target repo. If
`../../crosscheck-shared/gate.md` is missing, stop: the install is incomplete (README,
"Install"). Read these in full now; their rules are part of this skill:

- `<shared dir>/gate.md`
- `<shared dir>/options.md`
- `<shared dir>/run.md`
- `<shared dir>/codex.md`
- `<shared dir>/gemini.md`
- `<shared dir>/egress.md`
- `<shared dir>/tiers.md`
- `<shared dir>/planning.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## Run it

Follow `planning.md` from step 0 to step 7, including the parts marked **tri
only**. For this skill:

- **Critics:** Codex and Gemini. Four passes per round: each critic, both
  lenses.
- **Menu:** both questions. With "No Gemini this run", offer /dual-plan
  instead: a plan is never called tri-plan reviewed with a critic missing.
- **Sign-off** needs both critics, on both lenses, on the final plan.
- A point both critics raised on their own is very likely real. Check it
  against the code all the same.
- **Closing review:** /tri-review.
- **Co-coder**, only when the user asks for it: read
  `../dual-plan/SKILL.md`, "Codex as co-coder", and follow it unchanged.
