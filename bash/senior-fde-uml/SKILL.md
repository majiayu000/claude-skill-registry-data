---
name: senior-fde-uml
description: Generate validated Mermaid UML diagrams (Use Case, Data Model, and Sequence/Activity Flow) in docs/uml/ from docs/BRD.md and docs/SRD.md. Use after senior-fde-srd. Do NOT scaffold mvp/ from this skill; always route to senior-fde-plan next.
license: MIT
allowed-tools: "Bash(python3:*)"
---

# Senior FDE Step 5: Visual Blueprints (Mermaid UML)

## Instructions

### Step 1: Load BRD and SRD
Read `docs/BRD.md` and `docs/SRD.md`. Consult `references/mermaid-patterns.md` for syntax rules.

### Step 2: Generate Three UML Diagrams
Create `docs/uml/` and write:
1. `docs/uml/use-case.mmd`: flowchart LR mapping actors to REQ-XX goals.
2. `docs/uml/data-model.mmd`: erDiagram showing entities, keys, and relationships.
3. `docs/uml/activity-flow.mmd`: sequenceDiagram showing ingestion, model evaluation, governance gates, and rate-limited dispatch.

### Step 3: Run Spec Gate & Advance State to 06-PLAN
Write `docs/ARCHITECTURE.md` linking all three diagrams, then run:
```
python3 skills/senior-fde-mvp/scripts/validate_spec.py
```
Update `docs/STATE.md` to `Phase: 06-PLAN` and prompt the user to run `senior-fde-plan`.
