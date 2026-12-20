---
name: senior-fde-eval
description: Test whether each senior-fde skill triggers accurately on target prompts and does NOT over-trigger on unrelated coding or support requests. Use when adding or renaming a skill, editing any SKILL.md description, or before shipping a release. Do NOT use to grade MVP runtime behavior (that is senior-fde-verify).
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE: Skill Trigger Eval

## Purpose
Prove, offline and deterministically, that the eleven senior-fde skills fire on their intended prompts and stay silent on unrelated work. This guards against description drift that would cause `using-senior-fde` to mis-route or hijack generic coding requests.

## Instructions

### Step 1: Run the eval
```bash
python3 skills/senior-fde-eval/scripts/eval_triggers.py
```
Exit code is `0` only if every positive prompt resolves to its expected skill and every negative prompt resolves to no skill.

### Step 2: Interpret failures
- **Missed trigger** (positive prompt → wrong/no skill): the target skill's `description` lacks a WHEN phrase the prompt uses. Tighten the `description`'s WHEN clause.
- **Over-trigger** (negative prompt → any skill): the matched skill's `description` is too broad or is missing a negative trigger ("Do NOT use for ..."). Add the exclusion.

### Step 3: Re-run before shipping
Any change under `skills/*/SKILL.md` must be followed by a green `eval_triggers.py` run. Wire this into CI alongside `scripts/test_repo.py`.

## Scoring rules
The eval uses a frontmatter-only lexical match: for each prompt it tokenizes the prompt and the skill `description` (plus the folder `name`), scores by weighted overlap on WHAT/WHEN tokens, and penalizes tokens listed after "Do NOT". The highest-scoring skill wins if its score exceeds a minimum confidence threshold; otherwise no skill fires. No LLM call is required, so the eval is reproducible and free to run in CI.
