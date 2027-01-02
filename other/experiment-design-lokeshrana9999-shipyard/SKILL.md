---
name: experiment-design
description: Plans the smallest credible trial that could change an open decision. Use when asked "what should we try?", "how can we tell which cause fits?", or "design a pilot" to resolve uncertainty. Not for fixed regression checks or scoring changes to agent instructions.
---

# Experiment design

Find the decision, its owner, the baseline and credible alternatives, available materials, cost of a wrong choice, budget and constraints. Recover what you can, state reversible assumptions and ask only when a missing choice materially changes the protocol or cannot be left as a decision rule. Pick a feasibility probe, a test that distinguishes rival explanations or a comparative trial. If every plausible result leads to the same action, recommend skipping the trial and explain why.

On every invocation, look for and read `.claude/shipyard/experiment-design.md` in the project root if it exists. Use its [optional settings](references/overlay-example.md) as defaults for the current request. Without a project root or settings file, derive limits and criteria from the request and available context.

## Design the protocol

- [ ] **Predict a decision-changing difference.** Name the alternatives or rival explanations and what you would observe under each. Include the current method or doing nothing when viable. Target the assumption that could invalidate the most downstream work.
- [ ] **Choose cases and units.** Name what receives each treatment and what constitutes an independent observation for the decision. Choose representative cases and, when useful, a boundary case that could reverse the choice. Explain what the available time, material and independent cases can establish. Repeated readings on one sample can test repeatability. Count that sample once when judging how broadly the result applies.
- [ ] **Set the comparison conditions.** Name the variable and what stays fixed. Address order, selection, fatigue and carryover where relevant. Pair comparable cases where it helps. Balance or randomize order when feasible. For subjective observations, define what each rating means in observable terms, hide labels where feasible and record disagreement.
- [ ] **Check the measurement.** Specify the primary observation with its unit, denominator or rating anchors as appropriate, adverse outcomes and their detection, and an invalid-reading rule. Use a known-good or deliberately faulty example where practical. Capture raw observations, conditions, repetitions, anomalies and exclusions with their reasons.
- [ ] **Set rules before seeing results.** State the smallest worthwhile difference, binding limits and budget or other stopping rule. Derive thresholds from stated requirements or measured constraints. Label any provisional values or illustrative examples. If priorities trade off without an agreed exchange rate, report them separately and show where the choice would flip. Leave the value judgment with its owner.
- [ ] **Decide for each credible result.** Describe when to advance, reject or constrain, and when to return a tradeoff to its owner. If practical equivalence is supported within agreed bounds, apply the agreed cost or reversibility preference. If evidence is inconclusive, retain uncertainty and name the smallest useful follow-up. Treat a tie or failure to detect a difference alone as inconclusive about equivalence. For invalid measurements, stop interpretation of affected readings, diagnose the problem and state what must be repeated.

## Hand back a runnable plan

Give the decision, materials, time or resource estimate and basis, numbered procedure, a small observation sheet, and decisions for favorable, adverse, mixed, inconclusive or invalid outcomes as applicable. Include the limits of what the trial could establish. Scale detail to the decision. A second operator should be able to act on a favorable result, a tie and a faulty reading without inferring the author's preference.

A design-only request ends with the protocol. If execution is also authorized, stop at the agreed limit and record results and deviations alongside the original plan. Label post-result procedure changes or new interpretations as exploratory and identify the fresh evidence needed to confirm them. Keep the comparison scoped to the conditions actually tested.

Close with one concrete `next:` line giving the earliest useful action or reason to stop. Keep the handoff within the current scope.

`next:` Use the decision rules when the trial is authorized, or record an agreed requirement for design-tests.
