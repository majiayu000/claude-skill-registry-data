---
name: mnc-app-evals
description: 'Build evals for an LLM feature in the user''s app: a fixed dataset, graders (exact, rubric, model-graded), a baseline score and a CI threshold. Use when the product itself calls an LLM.'
---

# Evals for an LLM feature

> Department: **Evals lab** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Collect 20 to 100 real or realistic inputs, with expected outputs or a rubric. Include hard and adversarial cases.
2. Pick graders:
   - exact or regex match for structured output;
   - JSON schema validation;
   - a rubric scored by a model, with the rubric written down and spot-checked by a person.
3. Run the current version to get a baseline score.
4. Add the eval run to CI with a threshold: fail the build if the score drops more than an agreed margin.
5. Record dataset size, graders, baseline and threshold in `.mnc/evidence/evals.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event evals test "app evals run"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
