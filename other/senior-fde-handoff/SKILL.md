---
name: senior-fde-handoff
description: Package a client-ready deliverable brief, 3-minute live demo script, and production hardening runbook in docs/HANDOFF.md. Use after senior-fde-verify passes. Do NOT run before docs/VERIFICATION.md exists.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 9: Customer Deliverable Package & Runbook

## Instructions

### Step 1: Confirm Verification Gate
Verify `docs/VERIFICATION.md` exists with zero `[FAIL]` rows.

### Step 2: Generate docs/HANDOFF.md
Create a concise, executive-ready handoff package containing:
- **3-Minute Live Demo Script**: Exact UI clicks and curl commands proving the custom FDE workflow end-to-end.
- **Customer Deliverables Index**: Links to `docs/BRD.md`, `docs/SRD.md`, `docs/uml/*.mmd`, `docs/PLAN.md`, `docs/VERIFICATION.md`, and `mvp/`.
- **Production Hardening Roadmap**: Clear separation between MVP stubs and Phase-2 enterprise hardening (dedicated IdP/SSO, Terraform/Helm VPC isolation, managed Postgres, OpenTelemetry traces).

### Step 3: Finalize State
Mark `Phase: COMPLETED` in `docs/STATE.md` and present the handoff summary.
