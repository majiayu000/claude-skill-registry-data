---
name: deliberate-reflection
description: Metacognitive verification pattern for autonomous agents to critique intermediate hypotheses, detect epistemic drift, and prevent silent errors before code mutation.
---

# Deliberate Reflection

## Objective
Enforce structured self-critique cycles prior to irreversible disk, network, or git mutations, reducing hallucination rates and grounding actions in verifiable evidence.

## Reflection Architecture

```mermaid
flowchart TD
    A[Initial Plan / Draft Hypothesis] --> B[Self-Critique Phase]
    B --> C{Potential Failure Modes Identified?}
    C -->|Yes| D[Formulate Counter-Evidence / Mitigation]
    D --> A
    C -->|No| E[Evidence-First Execution Gate]
    E --> F[Execute Mutation / Tool Call]
```

## Mandatory Audit Triggers
Trigger deliberate reflection whenever:
1. Editing production database migrations or deleting filesystem trees.
2. An automated test fails unexpectedly after a refactor.
3. Consuming external third-party APIs without schema validation.
4. Synthesizing more than 50 lines of complex architectural glue code.

## Protocol Questions
Before calling mutation tools, the agent must evaluate:
- **Premise Verification**: "Is my understanding of the problem rooted in actual file contents, or an unverified assumption?"
- **Falsification Test**: "What single observation would prove my proposed solution incorrect?"
- **Blast Radius**: "If this command fails midway, what state does the repository remain in?"

