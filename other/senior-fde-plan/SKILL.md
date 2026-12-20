---
name: senior-fde-plan
description: Decompose docs/SRD.md and docs/uml/ into an atomic, wave-ordered implementation plan (docs/PLAN.md) sized for fresh-context execution. Use after senior-fde-uml before writing any code in mvp/. Do NOT skip this step.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 6: Atomic Wave Implementation Plan

## Instructions

### Step 1: Load Approved Blueprints
Read `docs/BRD.md`, `docs/SRD.md`, and `docs/uml/*.mmd`.

### Step 2: Author docs/PLAN.md
Break the MVP into 3 waves (3 to 5 self-contained tasks) so each wave can be executed and verified independently:
- **Wave 1 (Math/Domain Engine & Persistence)**: Pure-Python model, SQLite schema, and multi-sector seed data.
- **Wave 2 (Telemetry Evaluator, Governance Gate & Rate-Limited Worker)**: API routes, deduplication, mock ERP, and circuit-breaker worker.
- **Wave 3 (Reliability Dashboard & Interactive Simulator)**: Single-page UI with inline SVG chart and simulation triggers.

Every task MUST specify: Task ID, target SYS-XX, exact Files, and a concrete CLI Acceptance Command.

### Step 3: Update State
Set `Phase: 07-MVP` in `docs/STATE.md` and prompt the user to run `senior-fde-mvp`.
