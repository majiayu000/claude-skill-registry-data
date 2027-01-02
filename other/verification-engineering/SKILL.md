---
name: verification-engineering
description: Use to decide what to verify, design scenarios or probes, judge whether evidence is sufficient, or build, audit, and prune verification methods and maps. Follow an established check directly for routine runs.
metadata:
  version: "1.0.4"
---

# Verification engineering

Start with the decision someone will make. What could go wrong while the checks they have today still pass? The answer tells you where to look. It can also tell you when to stop. Use the [glossary](./glossary.md) to find the name of a technique or distinguish related concepts such as a criterion and a test oracle.

Use this method whenever you need to make that judgment, even halfway through a run. Passing a new filename to an existing comparison is routine. Deciding which differences to ignore changes what the comparison can detect. A one-line filter can make that decision.

## Frame the question

State the **claim** in terms of the object, conditions, and outcome that matter to the decision. A **criterion** says what would satisfy it. Get that rule from an agreement, a standard, an accepted example, or an independent derivation. The current implementation tells you what to investigate. When two sources imply different judgments, show the deciding example to the owner of the requirement.

Before turning an edge case or invalid input into an acceptance check, read [Contract scope](skill://engineering-judgment/principles/contract-scope.md). Derive assertions from postconditions, including specified exceptions. When several results are valid, assert only their guaranteed properties. Keep out-of-contract observations separate from regression expectations.

A **scenario** puts the object in conditions where the difference would show up. A **method** tells someone how to obtain the observation and apply the criterion. The observation becomes useful **evidence** when a reader can tell which object, operation, and moment it describes. A **conclusion** says how much of the claim that evidence settles.

For example, a guide promises that a visitor can leave a kiosk with a printed receipt. A confirmation screen looks the same when the printer queue stalls. Give a visitor a transaction with a distinctive amount. Check the slip in their hands before they leave, including the amount. A second claim about electronic delivery needs its own observation.

Recover the version, scope, prior decisions, available checks, and permissions from the object and its materials. Inspect what the checks actually judge. Resolve consequential choices with the user before building on them. Save the agreement where the next operator will look. A single worked example with its source can settle a small question.

## Choose the work

Start at the decision still open. These pages address different problems in the same job.

- [Design scenarios](./references/scenarios.md) when deciding what can go wrong, which cases distinguish it, how much coverage is enough, or what another check would add.
- [Select a method](./references/method-selection.md) when choosing an observation point, comparing techniques, or deciding between a one-time procedure and reusable tools. Start here for data, documents, devices, and human or agent assessments too.
- [Operate a real application](./references/live-operation.md) when a claim depends on a user path, a live dependency, an instance you control, or an effect outside the interface.
- [Build a verification map](./references/verification-map.md) when someone needs to find and run a check from a feature name, a control, or a symptom. Use it to review a map as well.
- [Preserve judgments](./references/results.md) when collecting events, handling partial results, or combining outcomes across failures, cancellation, and cleanup.
- [Check the method](./references/method-validation.md) when a result is suspect, a new check needs calibration, or an intervention could change what you observe.
- [Maintain the checks](./references/maintenance.md) when reviewing an existing collection, retiring brittle or redundant tests, updating an affected path, or auditing coverage without a known change.

## Decide what to deliver

Match the work to the gap. If a different input exposes the error through an existing check, give the operator that input and the expected distinction. If the check loses the decisive observation, fix that part. Before adding a lasting asset, identify the error it catches or the recurring work it saves. Count the cost of operating it and keeping it accurate.

For a design request, deliver the proposed method, its basis, and the cases that will show whether it works. For construction or repair, use the method through the entry point you are handing over. Check a discriminating case and inspect the evidence after cleanup. If a prerequisite blocks a judgment, name the attempted operation, the affected claim, and what would allow it to resume. Keep the other results.

Give the next operator the working entry, conditions, scope, and interpretation. For repeated use, keep the basis, consequential decisions, calibration results, and maintenance responsibility with the object or its task. A project-specific Skill can expose those instructions to agents. Follow the project's authority for changing the object or accepting the result.
