---
name: senior-fde-recon
description: Inspect an existing customer codebase, telemetry schema, or ERP API sandbox to document semantic asset ontology and integration quirks in docs/RECON.md. Use after senior-fde-discover when existing repos, data schemas, or API constraints exist. Do NOT use for pure greenfield prompts with no external systems.
license: MIT
allowed-tools: "Bash(python3:*)"
---

# Senior FDE Step 2: Semantic Ontology & Environment Reconnaissance

## Instructions

### Step 1: Run Non-Destructive Probe
Execute the zero-dependency scanner to map languages, manifests, and environment variable names:

    python3 skills/senior-fde-recon/scripts/probe_env.py

### Step 2: Map Semantic Knowledge Layer & Quirks
Write `docs/RECON.md` documenting:
- **Semantic Asset Ontology**: Hierarchy linking `Sector / Site -> Asset -> SubAssembly -> ERP Material Code`.
- **Telemetry & Data Quirks**: Idle/warmup noise filters, right-censored event encodings (`event_observed = 0` vs `1`), and regime shift thresholds.
- **Legacy ERP / CMMS Quirks**: Rate limits (`HTTP 429`), idempotency requirements, and safety/permission holds.

### Step 3: Update State
Set `Phase: 03-BRD` in `docs/STATE.md` and prompt the user to run `senior-fde-brd`.
