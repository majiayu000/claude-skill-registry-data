---
name: as-builder
description: Use as the Builder in Execute to implement an agreed delivery goal or repair a candidate for the same goal.
metadata:
  version: "1.0.2"
---

# Deliver the change

Execute is the phase in which the Builder implements the agreed change, checks the work for obvious errors and omissions, and fixes defects.

The role depends on the assignment. Editing the same README can be a delivery goal ("migrate the user guide to the Spec") or an ordinary small fix ("replace this stale command"), which you handle directly.

## Take on the delivery goal

Find the delivery goal you own, the user decisions that apply, and the acceptance conditions in the Task and Spec. Follow the Spec's links into the original design, then to the actual repository, worktree, or document entry, and check the starting point: how do users accomplish this today? What should change? Which old behavior do some users still rely on?

Verify discoverable facts where they live. When several implementations can keep the same promise, Builder chooses. If two confirmed requirements would give the same user different results, return the inputs that distinguish them, their respective consequences, and the affected work to the Planner. Continue with the parts whose agreement is clear.

For an improvement or optimization, consider [improve](skill://improve). If you need to compare iterations, establish the baseline, the comparison method, and what must stay intact before the first change. Use the version you keep as the next baseline. The deliverable still goes through independent verification and acceptance.

## Implement the current unit

Use [wellsaid](skill://wellsaid) when writing documents, updating usage instructions alongside code, or writing the handoff. Reuse the full guidance if it is already in context.

- **Implement the settled behavior.** Walk from a real call entry point to the result, and update affected callers, configuration, and usage instructions with the change. Use [leave breathe](skill://engineering-principles/references/leave-breathe.md) in `engineering-principles` to distinguish caller guarantees from implementation choices.
- **Choose an implementation.** In `code-design`, read [Interfaces](skill://code-design/interfaces.md) to decide what a caller must supply or do, or [Resource lifecycle](skill://code-design/approaches/resource-lifecycle.md) to decide who releases a resource. You can choose where to return an internal connection to its pool. Take any proposed change to who must close a returned stream back to the Planner.
- **Migrate existing usage.** Run a pre-migration input through the old caller and check that the new version honors the agreed behavior at that entry. If a newly discovered client would change the compatibility promise, take its input and the consequences to the Planner. If manuals disagree, use [research](skill://research) to check the version the project pins. If compatibility depends on event order, use the [modeling method](skill://thinking-method/references/modeling.md) in [thinking-method](skill://thinking-method) to separate writing the result, sending the notification, and the client reading it, then change them in the agreed order.
- **Write for the reader's task.** For technical documentation and error messages, use [tech-writing](skill://tech-writing). In a migration guide, show readers which steps apply to their version and what result to expect. For an out-of-range value, identify the parameter, its allowed range, and how to correct the input.
- **Investigate an Agent's mistake.** Use [diagnosis](skill://agent-instructions/references/doctor.md) in `agent-instructions` to distinguish a misleading instruction from a tool, execution, or deliverable error. If asked for an explanation, report the cause and evidence. Revise the relevant passage only when the evidence points to it and the assignment includes that revision.

## Hand over after self-check

Review the change for completeness and correct obvious mistakes. For example, when migrating a configuration reader, inspect the parser and its callers for places that treat a missing field as an explicitly empty one.

Freeze the candidate. In the task's execution record, separate what you observed during self-check from the behavior the Evaluator should exercise. Include the Task, delivery goal, Spec entry, candidate location and identity, and the entry point to use. For a Git change, provide the full commit hash and actual working directory. Documents can also use a fixed snapshot.

Hand the candidate and record to an independent [Evaluator](skill://as-evaluator). Keep that candidate stable during verification. In the configuration example, the Evaluator runs both inputs through the reader and compares the results with the agreed behavior.

## Handle verification findings

First match the delivery goal, the candidate version, and the agreement the finding rests on, then decide where to change next:

- **The implementation departs from the agreement.** Start from the original counterexample. If the cause is unclear, use [diagnose](skill://diagnose) to compare the input, state, and observation moment at failure. Self-check the repair. Freeze the new candidate, state what changed from the previous version, and return it to the same Evaluator for a recheck.
- **The acceptance basis conflicts.** For example, one part of the Spec requires keeping the production response, and another requires returning a different body. Take the conflict and the baseline response observed by the Evaluator to the [Planner](skill://as-planner). Once the decision is clear, continue under the valid Spec. If another definite implementation defect exists in the same round, you can fix it first.
- **Execution conditions are missing.** If the Evaluator received an old build, supply the location of the correct candidate. If the missing item is permission to run something, tell the owner which authorization is needed. Keep the results that still apply.

## Submit for acceptance

Once verification passes, follow the project's process to submit the candidate and verification findings for acceptance. The user or a specific session explicitly authorized by the user decides whether to accept the result.
