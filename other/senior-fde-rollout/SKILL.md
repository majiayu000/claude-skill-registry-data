---
name: senior-fde-rollout
description: Plan the staged production rollout, monitoring dashboards, on-call rotation, and incident-response runbook in docs/ROLLOUT.md. Use after senior-fde-handoff when the customer moves from pilot to production. Do NOT use during pilot or before VERIFICATION.md passes.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 10: Staged Production Rollout

## Why this step exists

Anthropic and OpenAI FDE postings both call out "owning the deployment through adoption" as the role's distinguishing trait. A clean HANDOFF.md still leaves open: who watches the dashboards, who gets paged, what the rollback trigger is, and how traffic ramps up. ROLLOUT.md answers those four questions in writing.

## Instructions

### Step 1: Gate
Verify `docs/VERIFICATION.md` has zero `[FAIL]` and the customer has signed off on `docs/HANDOFF.md`.

### Step 2: Write docs/ROLLOUT.md with four sections

1. **Traffic ramp** – canary -> 10% -> 50% -> 100% with the metric gate between each stage (for example p95 latency < 400ms, error rate < 0.5%, decision-override rate < 2%).
2. **Dashboards** – name the three to five charts on-call actually watches (request rate, decision mix, breaker state, worker queue depth, 429 rate). Link to the monitoring tool.
3. **On-call rotation** – named owner for weeks 1-4, named owner for steady state, pager thresholds, escalation path.
4. **Incident response** – rollback command (one copy-pasteable line), kill switch (feature flag name), post-incident review template.

### Step 3: Dry-run the rollback
Execute the rollback command in staging and record the wall-clock time to full revert in ROLLOUT.md. If it takes longer than five minutes the plan is not ready.

See `references/rollout-template.md`.
