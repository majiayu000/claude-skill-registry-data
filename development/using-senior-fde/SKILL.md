---
name: using-senior-fde
description: Entry router and phase state manager for Senior Forward Deployed Engineer (Senior FDE) engagements. Use whenever a user starts a new deployment, mentions "senior-fde", "FDE", "discovery to MVP", "BRD", "SRD", or asks to build a custom solution before specifications exist. Do NOT use for general code refactoring, bug fixes, or writing application code before the spec gate passes.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Orchestrator

## Mandatory Rule
Do NOT write application code before `docs/BRD.md`, `docs/SRD.md`, `docs/uml/*.mmd`, and `docs/PLAN.md` pass validation.

## Phase State Machine
1. Read `docs/STATE.md` if present; otherwise initialize `docs/STATE.md` at `Phase: 01-DISCOVERY`.
2. Execute strictly one atomic phase at a time and update `docs/STATE.md` at each exit gate:
   - `01-DISCOVERY` -> `senior-fde-discover` (`docs/DISCOVERY.md`)
   - `02-RECON` -> `senior-fde-recon` (`docs/RECON.md` — map OT/IT semantic ontology & environment quirks)
   - `03-BRD` -> `senior-fde-brd` (`docs/BRD.md` with `REQ-XX` scope IDs)
   - `04-SRD` -> `senior-fde-srd` (`docs/SRD.md` with `SYS-XX` contracts & governance rules)
   - `05-UML` -> `senior-fde-uml` (`docs/uml/use-case.mmd`, `data-model.mmd`, `activity-flow.mmd`)
   - `06-PLAN` -> `senior-fde-plan` (`docs/PLAN.md` atomic wave tasks)
   - `07-MVP` -> `senior-fde-mvp` (run `validate_spec.py --target-phase 07-MVP` gate, then build `mvp/`)
   - `08-VERIFY` -> `senior-fde-verify` (run multi-step simulation & eval suite into `docs/VERIFICATION.md`)
   - `09-HANDOFF` -> `senior-fde-handoff` (`docs/HANDOFF.md` customer deliverable package)
   - *(between `06-PLAN` and `07-MVP` for probabilistic deliverables)* `senior-fde-eval-design` (`docs/EVALS.md` rubric and golden set)
   - *(after `09-HANDOFF`, production ramp)* `senior-fde-rollout` (`docs/ROLLOUT.md` staged ramp + runbook)
   - *(parallel to rollout, customer team)* `senior-fde-enable` (`docs/ENABLEMENT.md` training plan)
   - *(T+14 days post go-live)* `senior-fde-codify` (`docs/CODIFY.md` reusable assets + product feedback)

## Skill-quality gate
Before releasing or editing any `SKILL.md`, run `senior-fde-eval`
(`python3 skills/senior-fde-eval/scripts/eval_triggers.py`) to confirm every
skill still triggers on its target prompts and stays silent on unrelated coding
requests. Runs offline, stdlib only, deterministic.
