---
name: scientific-validation
description: Test mathematical or empirical claims against independent evidence, counterexamples and reproducible controls.
---

1. State the claim with its domain, assumptions, units and a result that would refute it. Set tolerances before inspecting outcomes.
2. For a proof, check each implication and look for counterexamples at singularities and limiting cases. For code, compare small exhaustive cases with an independent derivation or high-precision oracle. A round trip can hide matching bugs.
3. For experiments, isolate the proposed cause with a baseline and an ablation. Separate tuning data from evaluation data, check for leakage and quantify uncertainty across independent samples.
4. Report the strongest supported claim, unresolved assumptions and smallest failing case. Distinguish proof from sampled agreement. Record revision, inputs, seeds and replay command.
