---
name: principles
description: "Twenty-five engineering principles with names you can steer by, such as subtract before you add, prove it works, and test behavior not implementation. Use when making a design, debugging, testing or scope decision, when a diff feels too big, or when the user names one of the principles."
metadata:
  stage: build
---

# Principles

Choose the most specific row for the decision in front of you. Open only its
linked reference. Reuse it for the same decision. Open another only for a
different decision or an explicit request. When a principle changes the work,
name it and explain what changed. Project approvals still apply.

## Scope and design

| Principle | Reach for it when |
| --- | --- |
| [The Algorithm](references/the-algorithm.md) | A proposed solution may solve the wrong requirement |
| [Laziness Protocol](references/laziness-protocol.md) | Sizing a diff, or tempted to add a layer |
| [Subtract Before You Add](references/subtract-before-you-add.md) | Adding to, refactoring or rewriting old code |
| [Foundational Thinking](references/foundational-thinking.md) | Before writing logic: types and data structures |
| [Redesign From First Principles](references/redesign-from-first-principles.md) | A new requirement meets an existing design |
| [Minimize Reader Load](references/minimize-reader-load.md) | Code is hard to trace |
| [Outcome-Oriented Execution](references/outcome-oriented-execution.md) | Planned rewrites and migrations |
| [Experience First](references/experience-first.md) | Product, UX or scope trade-offs |
| [Exhaust the Design Space](references/exhaust-the-design-space.md) | A new interaction or design with no precedent |
| [Build the Lever](references/build-the-lever.md) | Work that a script could do or prove |

## Architecture

| Principle | Reach for it when |
| --- | --- |
| [Model the Domain](references/model-the-domain.md) | Stateful logic, or branches that multiply |
| [Boundary Discipline](references/boundary-discipline.md) | Validation, error handling, framework adapters |
| [Type System Discipline](references/type-system-discipline.md) | Designing types or signatures |
| [Make Operations Idempotent](references/make-operations-idempotent.md) | Commands and jobs that can crash or retry |
| [Migrate Callers Then Delete Legacy APIs](references/migrate-callers-then-delete-legacy-apis.md) | Replacing an internal API |
| [Separate Before Serializing Shared State](references/separate-before-serializing-shared-state.md) | Two writers could touch the same thing |

## Proof

| Principle | Reach for it when |
| --- | --- |
| [Prove It Works](references/prove-it-works.md) | Before saying done |
| [Fix Root Causes](references/fix-root-causes.md) | Debugging |
| [Attack the Premise](references/attack-the-premise.md) | Two fixes failed the same check |
| [Sequence Verifiable Units](references/sequence-verifiable-units.md) | Work with many steps, and the order of commits |
| [Test Behavior, Not Implementation](references/test-behavior-not-implementation.md) | Writing, changing or keeping a test |
| [Explain the Number](references/explain-the-number.md) | Before trusting or reporting a measurement |

## Working with agents

| Principle | Reach for it when |
| --- | --- |
| [Guard the Context Window](references/guard-the-context-window.md) | Large outputs, long files, repeated reads |
| [Never Block on the Human](references/never-block-on-the-human.md) | Tempted to ask about reversible work |
| [Encode Lessons in Structure](references/encode-lessons-in-structure.md) | Writing the same instruction twice |
