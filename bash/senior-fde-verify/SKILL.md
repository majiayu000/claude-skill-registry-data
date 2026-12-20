---
name: senior-fde-verify
description: Execute multi-step simulation safety checks and eval tests against every REQ-XX and SYS-XX to produce docs/VERIFICATION.md before completion. Use after senior-fde-mvp. Do NOT mark requirements complete without runtime proof.
license: MIT
allowed-tools: "Bash(python3:*) Bash(curl:*)"
---

# Senior FDE Step 8: Multi-Step Simulation & Eval Verification Gate

## Mandatory Rule
No requirement may be marked `[PASS]` without executing a runtime test and recording observed output.

## Instructions

### Step 1: Execute Automated Spec & Runtime Smoke Checks
```
python3 skills/senior-fde-mvp/scripts/validate_spec.py
python3 skills/senior-fde-verify/scripts/smoke_test.py
```

### Step 2: Run Multi-Step Simulation & Safety Suite
Verify against `docs/BRD.md` and `docs/SRD.md`:
1. **Model Accuracy Check**: Verify survival/prediction math against censored and uncensored test inputs.
2. **Idempotency & Replay Check**: Replay duplicate critical telemetry packets and verify duplicate tickets are suppressed.
3. **Rate-Limit & Circuit-Breaker Check**: Simulate upstream HTTP 429 throttling and verify bounded retries without infinite loops.

### Step 3: Write docs/VERIFICATION.md
Record all test inputs, commands, and observed responses in `docs/VERIFICATION.md`. Update `docs/STATE.md` to `Phase: 09-HANDOFF` and prompt the user to run `senior-fde-handoff`.
