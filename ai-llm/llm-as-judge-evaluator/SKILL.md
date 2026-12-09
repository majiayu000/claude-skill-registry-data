---
name: llm-as-judge-evaluator
description: Multi-perspective LLM-as-a-judge evaluation protocol with calibrated grading rubrics and tie-breaker anchors.
---

# LLM-as-a-Judge Evaluator

## Objective
Systematically grade subjective aspects of agent responses (tone, conciseness, instruction following) using independent evaluator models.

## Rubric Principles
- 1-5 discrete scale with explicit criteria for each score tier.
- Chain-of-thought grading (require judge to output reasoning BEFORE score).
- Position bias mitigation (swap prompt order when comparing pairwise options).
