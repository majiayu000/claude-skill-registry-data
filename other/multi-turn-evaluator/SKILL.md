---
name: multi-turn-evaluator
description: Multi-turn evaluation framework assessing context retention, instruction adherence, and goal completion across extended dialogs.
---

# Multi-Turn Evaluator

## Objective
Evaluate agent trajectory coherence and state retention across multi-step conversation histories.

## Evaluation Dimensions
- **Instruction Persistence**: Does the agent retain initial constraints at turn 10?
- **State Consistency**: Are intermediate variables mutated accurately without rollback loss?
- **Tool Chaining Logic**: Are tools called in logically optimal sequence?
