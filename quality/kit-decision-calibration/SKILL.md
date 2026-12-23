---
name: kit-decision-calibration
description: Use when setting a Decision 1.1 abstention threshold.
license: MIT
---

# Choose when to stop for human review

1. Freeze the four labels and the exact `choice` question from
   `kit-agent-systems`. Keep permissions outside the routing experiment.
2. Label a representative sample including mandatory review, ambiguous inputs,
   paraphrases and out-of-scope requests. Reserve a separate holdout. The
   synthetic cases in `kit-llm-evaluation` exercise wiring, not calibration.
3. Agree on a maximum missed-review rate, minimum useful automation and
   available reviewer capacity **before** comparing thresholds. Include an
   always-review baseline. Scores are not authorization.
4. Join every observation to its label by case and repeat. Reject missing or
   duplicated rows. Count provider failures separately; never substitute
   successful review for an invalid answer.
5. Replay the same validated observations with the offline
   [threshold calculator](assets/calibrate.py.template) using the
   [worked example and denominators](references/guide.md). Inspect each
   slice and the cases whose effective route changes at the boundary.
6. Freeze one candidate, then evaluate on the untouched holdout. Record the
   deployment version, criteria order, dataset fingerprint and result counts.
   If no candidate qualifies, keep automatic dispatch off.

## Acceptance gates

- No input text, credentials or inference calls are needed by the calculator.
- Report missed reviews, unnecessary reviews and wrong automated actions
  separately; a fall in automation alone is not a quality gain.
- Re-evaluate after changing the deployment, labels, instructions or traffic mix.
