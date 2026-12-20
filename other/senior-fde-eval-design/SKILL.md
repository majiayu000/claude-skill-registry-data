---
name: senior-fde-eval-design
description: Design an eval harness and rubric (docs/EVALS.md) with golden task set, graders, and pass thresholds BEFORE building the MVP. Use between senior-fde-plan and senior-fde-mvp when the deliverable is an LLM, agent, or ML prediction system. Do NOT use for deterministic CRUD services where unit tests suffice.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 6.5: Eval Harness Design

## Why this step exists

Shipping an LLM feature without an eval set is shipping blind. Anthropic's "Building effective agents" and OpenAI's FDE job description both name the ability to design evals before code as the trait that separates a Forward Deployed Engineer from a prototyper. Rollouts fail here most often: the MVP technically works, no one agreed on the bar, and adoption stalls.

## Instructions

### Step 1: Confirm Plan Gate
Verify `docs/PLAN.md` exists and the SRD contains at least one requirement scoped to generative or probabilistic behaviour (`decision`, `retrieve`, `classify`, `predict`, `generate`).

### Step 2: Write docs/EVALS.md
Each entry traces to a `REQ-XX` and names:
- **Golden task set**: at least 20 labelled examples per requirement. Source from real customer data where possible, synthetic only as fill.
- **Grader**: exact match, numeric tolerance, LLM-as-judge with a locked prompt, or human review. Name the grader by type and give the pass threshold (for example `exact >= 0.95`, `judge >= 4.0/5`).
- **Failure modes to catch**: concrete regressions the grader must flag (hallucinated SKU, off-by-one lead time, refusal on valid input).
- **Dataset provenance**: `[Customer-sourced]`, `[Synthetic]`, `[Public benchmark]`.

### Step 3: Freeze the rubric
Add the EVALS.md checksum to `docs/STATE.md`. From this point the rubric is a contract: the MVP builder cannot move the bar, only the eval author with a note in VERIFICATION.md.

See `references/evals-rubric.md` for a filled template and grader-type cheatsheet.
