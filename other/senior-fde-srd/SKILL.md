---
name: senior-fde-srd
description: Translate docs/BRD.md into a Software Requirements Document (docs/SRD.md) covering traceability, mathematical/domain models, API contracts, and governed deployment rules. Use after senior-fde-brd. Do NOT use for CSS or frontend layout work.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 4: Software Requirements Document (SRD)

## Instructions

### Step 1: Load Upstream Artifacts
Read `docs/BRD.md` and `docs/RECON.md`. Collect every `REQ-XX` ID from `docs/BRD.md`.

### Step 2: Author docs/SRD.md
Follow `references/srd-template.md`:
- **Traceability Matrix**: Map 100% of `REQ-XX` IDs to system IDs (`SYS-01`, `SYS-02`, ...).
- **Zero-Dependency Stack**: Prefer pure Python 3.11 stdlib math + FastAPI + SQLite so cloud IDEs build in seconds.
- **Governed Deployment & Safety Rules**: Specify rate-limit buffers, idempotency keys, circuit-breaker retry caps, and audit logging.

### Step 3: Update State
Confirm 100% of `REQ-XX` IDs appear in `docs/SRD.md`, set `Phase: 05-UML` in `docs/STATE.md`, and prompt the user to run `senior-fde-uml`.
