---
name: senior-fde-brd
description: Generate a stakeholder-ready Business Requirements Document (docs/BRD.md) with numbered REQ-XX scope IDs from discovery and recon findings. Use after senior-fde-recon or senior-fde-discover. Do NOT use for low-level API schemas or database tables.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 3: Business Requirements Document (BRD)

## Instructions

### Step 1: Load Upstream Artifacts
Read `docs/DISCOVERY.md` and `docs/RECON.md` (if present).

### Step 2: Author docs/BRD.md
Follow `references/brd-template.md`:
- Keep language plain and executive-ready (under 500 words).
- Assign unique identifiers (`REQ-01`, `REQ-02`, ...) to every In-Scope (MVP Phase 1) capability.
- Explicitly list Out-of-Scope (Explicitly Deferred) items to prevent scope creep.

### Step 3: Update State
Verify every In-Scope capability has a `REQ-XX` ID, set `Phase: 04-SRD` in `docs/STATE.md`, and prompt the user to run `senior-fde-srd`.
