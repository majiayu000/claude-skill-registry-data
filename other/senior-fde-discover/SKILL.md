---
name: senior-fde-discover
description: Conduct structured Senior FDE customer discovery from raw meeting notes, transcripts, or problem statements to produce docs/DISCOVERY.md. Use when starting a new client deployment or running "senior-fde-discover". Do NOT use for general code refactoring or bug fixes.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 1: Customer Discovery and Bottleneck Extraction

## Instructions

### Step 1: Ingest Raw Context
Read the user's meeting notes, transcript, or problem statement. Consult `references/discovery-rubric.md` for extraction criteria.

### Step 2: Extract Operational & Differentiating Signals
Document in `docs/DISCOVERY.md`:
- **Customer Context & Why Generic SaaS Fails**: Specific domain edge cases (e.g., censored logs, intermittent connectivity, custom safety rules) that off-the-shelf SaaS fails to handle.
- **OT / IT Data Inputs**: Telemetry schemas, historian/CAN-bus poller intervals, and ERP/CMMS integration endpoints.
- **Primary Operational Bottleneck**: Quantified downtime cost, manual rework, or lead-time risk.
- **Target Outcome (MVP)**: Measurable vertical-slice objective within 2 to 4 weeks.

### Step 3: Resolve Critical Ambiguities
If fewer than three concrete facts are known regarding user roles, data inputs, or constraints, ask **at most 5 numbered discovery questions** and pause until answered.

### Step 4: Update State
Write `docs/DISCOVERY.md`, set `Phase: 02-RECON` (or `03-BRD` if no existing repo/API is provided) in `docs/STATE.md`, and prompt the user to continue.
