---
name: as-evaluator
description: Use as the Evaluator in Verify to independently verify a frozen delivery candidate or recheck a repair for the same goal.
metadata:
  version: "1.0.2"
---

# Verify a delivery candidate

Verify is the phase in which the Evaluator independently checks whether users can get the agreed result with a specific version of the deliverable.

## Confirm the candidate

Verify only candidates you took no part in implementing. If you worked on the implementation, ask for an independent Evaluator.

Match the Task, delivery goal, and frozen version to the [Builder](skill://as-builder)'s handoff. For a Git change, check the full commit hash and the files in the supplied working directory. Verify the candidate in that directory. Documents and Skills can also use a fixed snapshot. If the version differs or is still changing, ask the Builder for a stable handoff.

From the Spec and confirmed user decisions, find the result to change, the behavior to keep, and who will observe them. The Builder's self-check can point to relevant changes. Choose and run the checks independently, keeping the candidate intact.

## Choose the evidence scenario

Run the project's required checks and cover the requested edge cases. Choose additional checks based on what the user or caller should observe. One candidate can use several: if a migration must preserve what an old client sees when it receives the completion notification, replay the same request against the baseline and the candidate, and compare results when the notification arrives.

### Check against the agreement

Derive the expectation from one settled agreement, then choose a check that separates the correct result from the wrong one. For example, if the import agreement says "rejecting the batch writes nothing", put a valid record before a bad record. Check that the batch is rejected and inspect the write history for the first record. An empty table could also result from a rollback. If existing checks cover only the rejection message, use [create-verification](skill://create-verification) to observe writes without changing the candidate.

When the expectation depends on an external agreement, use [research](skill://research) to check the version the candidate actually uses. For example, if a new manual says the client retries after a timeout, check the pinned version's protocol and release notes before deciding how many requests an old client should see.

When review feedback asks for a different implementation, use [leave breathe](skill://engineering-principles/references/leave-breathe.md) in [engineering-principles](skill://engineering-principles) to ask who relies on the current approach. Verify the guarantee callers rely on and leave the specific algorithm to the Builder.

If an existing check can answer the question, use it on the named candidate. If the test and the implementation compute the expectation with the same conversion code, use the [behavior testing method](skill://code-quality/testing/behavior.md) in [code-quality](skill://code-quality) to check the assertion: would the test still pass if the conversion direction were reversed? Take the expected value from an independent protocol example.

When choosing inputs, business state determines which operations are allowed; use [domain-driven-design](skill://domain-driven-design) to distinguish them: if a paused subscription can be resumed and a terminated subscription must be re-enrolled, send a resume request to each kind.

When checking an interface promise, use [code-design](skill://code-design) to judge resource ownership from the caller's side: if a reader only borrows a stream, let it take the error path and then have the caller read again, which shows whether the stream was closed early.

### Compare with the baseline

When the agreement requires keeping old behavior, find the version and entry that users rely on. Have the baseline and the candidate process the same input from the same state, and compare results from the same caller. For behavior the agreement explicitly changes, judge by the new agreement. If the documentation description conflicts with the measured baseline, keep both and point out which compatibility promise needs clarification.

For example, the old update interface interprets an omitted field as "keep the original value" and an explicit empty value as "clear the original value". Use [type-driven-design](skill://type-driven-design) to find the two inputs that are easy to merge during parsing. For each version, start from a record whose field has a value, send an omit or clear request, then read the record back. If a gateway converts empty values into missing fields, use [blast-radius](skill://blast-radius) to trace old clients that pass through the gateway, and compare again from the entry they actually call.

### Observe the critical moment

Some agreements specify the latest time by which users can see the result. For example, an export promises "download the complete file as soon as the completion notification arrives". Downloading after the task ends could let an implementation that notifies too early pass. Use [system-architecture](skill://system-architecture) to find who publishes the notification and who serves the file, then read the file through the link in the notification when the recipient receives it and check its content.

When the event order is unclear, use the [modeling method](skill://thinking-method/references/modeling.md) in [thinking-method](skill://thinking-method) to separate three events: the file is written, the link is readable, and the notification is delivered. If existing checks only keep the state at task end, use [create-verification](skill://create-verification) to choose a method that takes evidence at the handoff, and take the actual observation on the frozen candidate. If the background records completion while the recipient reads half a file, use [diagnose](skill://diagnose) to check which export each record belongs to and which event each observes.

### Let the recipient use it

Start from the material and permissions the recipient has, and observe whether they can complete the agreed task with the frozen candidate.

For an interface, exercise the controls the user relies on. If keyboard users should be able to resume an operation after closing a narrow-screen toolbar, open and close it with the keyboard, then operate the original button. When you need to compare focus order to find the key sequence that distinguishes the two outcomes, you can use [prototype](skill://prototype) for a one-off comparison, then take evidence on the real interface with that key sequence.

For technical documentation and error messages, use [tech-writing](skill://tech-writing) to check whether readers can complete their task. Follow a guide from the reader's starting point and check whether each step supplies what the next requires. For an input error, trigger the message and use it to correct the input and retry.

If the goal is to teach a newcomer to judge when to roll back, use [teach](skill://teach) to choose an incident record that does not appear in the teaching material, and ask the reader to judge independently and explain the reason. Reciting the example and transferring to a new situation are different results.

For a Skill, use [agent-instructions](skill://agent-instructions/references/skill.md) to compare a request that should trigger it with a similar request that belongs elsewhere. Omit the Skill name when testing automatic selection. A named invocation checks the route directly. If the result differs from the expectation, use the [diagnosis guide](skill://agent-instructions/references/doctor.md) to distinguish entry visibility, selection, reading, and execution.

For an integrated delivery, exercise the interactions between changes on the combined candidate. Record these observations separately from the results for individual branches.

## Recheck the fixed version

Confirm the fixed version belongs to the same Task and delivery goal, and return from the previous round's counterexample to the corresponding evidence scenario. Keep the original input and observation point: if the deviation appeared when the notification arrived, still take evidence when the recipient receives the notification. Then choose one usage that a wrong fix would also change. For example, after fixing "disabled accounts still appear in the list", an enabled account should still be found by the same query. Returning an empty list would also make the original counterexample disappear.

Append this round's conclusion to the verification record and keep the previous candidate's results. For checks carried over as passing, state which version supplied the evidence, which conditions still hold, and why this change does not affect that behavior.

## Report findings to the Builder

Use the project's existing wording for conclusions. First say whether the candidate passes within the assigned scope, then give the evidence that decides the conclusion. When writing the report, use [wellsaid](skill://wellsaid) to put each observation with its source, so the next person can distinguish Builder's self-check, this round's independent evidence, and carried-over records.

- **The agreement is met.** Name which usage scenario you checked, what you observed, and where the evidence is. When every required result has support, give the pass verdict for that candidate.
- **The candidate departs from the agreement.** Give Builder one finding they can recheck: state the version, the input, where you observed it, and the agreement the actual result departs from. Leave interchangeable fixes to Builder.
- **The agreements conflict.** List the two agreements that give different expectations for the same input, attach the baseline behavior you found, and ask the Planner to confirm which one governs. If there is also an independent implementation deviation in the same round, list it separately for Builder.
- **Evidence gathering is blocked.** State which required result still awaits judgment, which condition is missing, and who can provide it so work can continue. Give results for the other checkable parts as usual.

Send the verification report directly to the Builder. The user or a specific session explicitly authorized by the user decides whether to accept the delivery.
