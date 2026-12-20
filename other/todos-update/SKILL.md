---
name: todos-update
description: 'Use when a message contains `TODO ADD: <requirement>` to record one requirement, when tasks are too vague or read as headings and need refinement into executable work, or when the user asks to update todos, resync the task list, say what to do next, or plan and tree have drifted apart. Not for retitling, reordering, or completing todos outside these branches.'
---

# Updating the task list three ways

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill has three distinct branches. Add records one requirement in two places and never executes it. Refine rewrites pending coarse items into executable work. Resync reconciles the list with what actually landed and names one next action. All writes stay reversible and local through the todo tool and the one durable source, with rollback through undo or version control and no remote mutation. No implementation happens here.

If one request asks for two or three of these operations at once and they conflict, stop before any write. Name the conflict and ask which branch to run. A single request runs a single branch.

## Branch add: record one requirement

This branch runs only when a message contains the literal `TODO ADD: <requirement>`. It does not deepen coarse lists, resync drifted lists, retitle, reorder, or complete work.

Pick the one durable source: use the current durable plan or specification when one clearly owns the work. If none exists, create or update `.outline/requirements/todo-add.md`. Never scatter the requirement across multiple documents. The durable source and the native todo must contain the same requirement in the same turn.

Follow this order, because the recovery rule depends on it:

1. Parse the text after the first `TODO ADD:` as one requirement. Reject an empty requirement as `Refused`; it writes nothing and names the rule. A message without the prefix is also `Refused` on this branch.
2. Compare it semantically with the current durable source and the native todo list.
3. If it is already present in both, return `Duplicate: no change` and stop. Both sides matching means no write.
4. If it conflicts with an existing requirement, write nothing. Ask one question that presents the two incompatible forms and wait. Return `Conflict`.
5. Assign the todo phase by the work owning module or domain, not by wording or chronology.
6. Before appending a native item, check for verified partial-failure replay: look for a verified native-only item carrying the `requirement-source-write-failed` marker whose native ID, owner, and normalized requirement all match the incoming requirement. When all three match, skip step 7 and repair only the missing durable record with permission, keeping the failure marker until both sides verify.
7. Append the native todo first, with a backlink or stable reference to the requirement source. Call the todo tool with op append, phase set to the phase name, and items holding the single requirement.
8. Update the durable requirement source with the same normalized requirement and the native todo identifier.
9. Verify both sides resolve to the same text and ownership.

Refusals that hold for the whole flow: no empty requirement, no durable-source write when native todo creation failed, no silent removal of a retained todo on partial failure, and no write while a conflict is unresolved.

Handle partial failure honestly. If native todo creation fails, do not touch the durable source. If the durable-source write fails after native todo creation, retain the native todo, mark it `requirement-source-write-failed`, and warn with the exact failed path and the recovery action. Do not claim success. Never silently remove the retained todo. Return `Partial failure`.

Replay handling. When a successful native append followed by a failed durable write left a verified native-only item marked `requirement-source-write-failed`, branch at step 6 before appending a native todo: bind its native ID, owner, and normalized requirement, and when all three match the incoming requirement, skip the native append and repair only the missing durable record with permission, retaining the failure marker until both sides verify. If native creation itself failed and neither record exists, take the ordinary add path. If both sides match, write nothing. A durable-only record, an unmarked native-only item, or any disagreement stops for reconciliation and never appends a second item.

Return exactly one of `Added`, `Duplicate`, `Conflict`, `Partial failure`, or `Refused`, plus the requirement-source path and native todo identifier when they exist. Adding a requirement records it and never executes it.

## Branch refine: turn vague items into executable work

Use this branch when the user asks to sophisticate the todos, says the tasks are too vague, or the list reads as headings rather than executable work. The full current task list must be present in context; without it, stop and say a task list is required.

You rewrite a coarse task list so every item names one behavior, sits where its dependencies are met, and carries a checkable finish line. Nothing leaves this session as a file, version control, or remote change. When a live todo tracker holds the list, rewrite pending items only. Completed and in-progress items stay as they are; report a compound or vague one among them instead of rewriting it, and never infer completion there. Write back with the tool patch operations. An append lands at the end of a phase, so in each phase find the first pending item that changes, append every pending item from that point to the end of the phase in final order, then remove their originals. Append a new phase after the existing ones. When the rewrite needs a different order of existing phases, leave the tracker unchanged and present the ordered rewrite. Replace the whole list, with op init and a list whose entries each carry a phase and items, only when the tool has no patch operation or no item is completed or in progress. With no live tracker, present the rewritten list in the reply and report that the tracker was left unchanged.

Classify each pending item into exactly one bucket:

- atomic: one behavior, executable as written.
- compound: hides two or more separable pieces of work.
- vague: names an area, not a change.
- unordered: correct, but placed where its dependencies are unmet.
- unverifiable: executable, but nobody can tell when it is done.

Split, order, then pin the finish line:

1. Split every compound item into atomic tasks. A task is atomic when it names one behavior and can be executed without a further design decision. Length is not the test: a one-line task that still forces a choice between two approaches is compound. Stop when no task hides more than one decision.
2. Draw the dependency edges. B depends on A only when B cannot function without the output of A, not merely because A feels earlier. Mark genuinely independent tasks as parallel. Introduce a phase only where a real barrier exists, never to make the list look organized.
3. Give every task one observable acceptance test: a command, an output, or a state someone can check. Stop when zero items remain vague or unverifiable and every task carries exactly one criterion.

Know when to stop instead of claiming success. If the list is empty, the finish condition holds vacuously; report that. If any task remains unclassified, unverifiable, or compound after one pass, do not claim success. Report the remaining items by class. On a diagnosis failure, write nothing and present the diagnostic; the original list is unchanged. When a tracker write fails part-way, stop, read the tracker back, and report the writes that succeeded and the list as it now stands.

The output is a rewritten task list where every item is atomic, ordered by real dependency, and annotated with one observable acceptance criterion each, or a terminal report listing the remaining unclassified or unverifiable items when the finish condition cannot be reached.

## Branch resync: reconcile with what landed

Use this branch when the user asks to update the todos, resync the task list, say what to do next, or the plan and the tree have drifted apart.

Gather the three sources first: the current task list and the codebase state (file reads plus test or command output), with conversation context about design decisions as the optional third source for spotting overtaken items. Never mark an item complete without proof: test output, a command result, or a `path:line` reference. Someone saying an item is done is the claim under test, not proof. If the codebase state cannot be fully determined, return a partial result with explicit gaps rather than pretending the list is clean.

Classify, prove, and write back:

1. Read the current task list. If an earlier write lost or overwrote items, recover their exact text, phase, and state from session history. For steps 2 through 5, include missing items and substitute recovered entries for damaged ones. Report gaps rather than guessing.
2. Inspect the codebase: read changed files, run targeted tests or commands, and check `path:line` references to determine what actually landed for every item.
3. Read conversation context for design changes that may have overtaken items.
4. Classify each existing item exactly once:
   - landed: done, with proof.
   - still-open: unchanged, still required.
   - overtaken: a design change made it unnecessary.
   - blocked: cannot proceed until something external clears.
   - newly-discovered: not on the list, found during the work.
5. Keep every landed claim attached to its proof (the test, the command output, or the `path:line` that demonstrates it). An unproven completion stays still-open; record the proof gap in the report.
6. Use the todo tool current identifiers or matching contract, not stale display text or assumed ordering. When the tool has patch operations, never reinitialize an existing list. Apply the patches in place, in this order:
   - Restore recovered items unless overtaken. Append missing items to their phase and amend overwritten items in place.
   - Append newly-discovered items to their phase.
   - Mark landed items done.
   - Remove overtaken items.

   When the tool can only replace the whole list, take a fresh full snapshot first. Capture the identity, text, completion, and in-progress state of each item. Do not write a replacement that cannot keep a required state. Otherwise write one replacement that carries the reconciled changes.

   Leave every other item untouched. Retagging does not reopen completed work. Read back the tracker. Verify that every landed item is done and no overtaken item remains. Check that each recovered or new item still required appears exactly once in its phase with the correct text and reconciled state. Verify that unaffected items retain their text and state.
7. Record a one-line reason for each overtaken item in the report. Never drop one silently. A dropped item with no recorded reason is indistinguishable from a forgotten item.
8. Name exactly one next action: the first still-open item whose blockers are all clear, stated as a concrete action rather than a heading. When two items tie, pick the one that unblocks more of the remaining list. When every remaining item is blocked, name the one blocker that has to clear first, one answer rather than a list.
9. Emit the delta only: what changed classification, and why.

If a todo tool call fails, stop writing and do not fabricate a list state. Read the tracker back and report the error, the writes that succeeded, and the list as it now stands. Say the list is unchanged only when no write succeeded.

The delta report lists Completed, Still open, Overtaken, Blocked, and New; every landed item cites its proof, and exactly one next action or one blocker is named. If any change remains unapplied or any stale item remains after read-back, report a partial delta instead of claiming reconciliation. List the remaining stale items and give a reason for each unapplied change.
