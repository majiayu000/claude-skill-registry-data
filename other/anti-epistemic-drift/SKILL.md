---
name: anti-epistemic-drift
description: Framework for preserving cognitive alignment, goal fidelity, and truthfulness in long-horizon agent trajectories.
---

# Anti-Epistemic Drift

## Objective
Detect and correct gradual goal corruption or false premise accumulation during multi-step autonomous reasoning loops.

## Verification Checkpoints
- Periodically compare current working goal with original user prompt.
- Anchor intermediate claims against verifiable filesystem or tool return artifacts.
- Enforce mandatory reality-check gates every 5 tool executions.
