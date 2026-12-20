---
name: senior-fde-enable
description: Produce docs/ENABLEMENT.md — a customer training plan with role-based curriculum, hands-on labs, and competency checks that transfers ownership from the FDE team to the customer's own engineers. Use in parallel with senior-fde-rollout. Do NOT use before HANDOFF.md exists.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 10b: Customer Enablement

## Why this step exists

Palantir's Echo programme and every durable FDE engagement share one trait: the customer can run the system without the deployment engineer. If the customer cannot reproduce the demo, modify a threshold, or triage a page on their own, the rollout is incomplete regardless of uptime.

## Instructions

### Step 1: Gate
Verify `docs/HANDOFF.md` exists.

### Step 2: Write docs/ENABLEMENT.md with three role tracks

Each track is 1-2 pages: curriculum, lab, competency check.

1. **Operator track** (business users): where to find decisions, how to override, how to request a model refresh. Lab: run three real cases through the UI. Check: operator explains each decision from first principles.
2. **Analyst track** (data owners): how to add a supplier lane, how censoring changes P90, how to regenerate the eval set. Lab: add a new lane and re-run evals. Check: analyst produces a passing EVALS.md row unsupervised.
3. **Engineer track** (platform team): local dev setup, how the worker and breaker work, how to roll back. Lab: induce a 429 storm in staging and watch the breaker open. Check: engineer rolls back and re-deploys unsupervised in under 10 minutes.

### Step 3: Schedule and record
List named attendees and dates per track. After each session record attendance and competency-check outcomes directly in ENABLEMENT.md.

See `references/enablement-template.md`.
