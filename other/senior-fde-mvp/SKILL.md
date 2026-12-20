---
name: senior-fde-mvp
description: Enforce deterministic spec validation and execute docs/PLAN.md wave-by-wave to scaffold a runnable vertical-slice MVP inside mvp/. Use after senior-fde-plan. Do NOT run before docs/PLAN.md exists.
license: MIT
allowed-tools: "Bash(python3:*) Bash(npm:*) Bash(npx:*) Bash(pip:*)"
---

# Senior FDE Step 7: Spec Gate and Wave MVP Execution

## Instructions

### Step 1: Execute Deterministic Spec & Plan Gate
CRITICAL: Before writing any application code, verify `docs/PLAN.md` exists and run:
```
python3 skills/senior-fde-mvp/scripts/validate_spec.py --target-phase 07-MVP
```
If validation exits with code 1, fix every `[FAIL]` item before writing code.

### Step 2: Execute docs/PLAN.md Wave-by-Wave
Build `mvp/` strictly following Waves 1, 2, and 3 in `docs/PLAN.md`:
- Use zero-external-API-key SQLite persistence and realistic domain seed data.
- Include `mvp/README.md` with exact install and run instructions.

### Step 3: Advance State
Update `docs/STATE.md` to `Phase: 08-VERIFY` and prompt the user to run `senior-fde-verify`.
