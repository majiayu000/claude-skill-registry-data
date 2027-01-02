---
name: engineering-judgment
description: Use when deciding whether an engineering measure is warranted, how far to take it, or when to adopt, defer, or reverse it. Also use to assess proposals, compare alternatives, revisit decisions, or explain and apply engineering principles.
metadata:
  version: "1.0.2"
---

# Engineering judgment

Engineering judgment answers one question: what action fits here, and where can we stop? Start from a real use, failure, or change. Identify who needs what result and which of their steps this decision changes. The judgment may take the form of a local implementation, a reply to a review comment, or a recommendation that needs someone's decision. Use the [glossary](./glossary.md) to look up a term or distinguish related concepts such as Business as Usual and Do Minimum.

When the user names a principle, look it up in [Engineering principles](./principles/README.md) for its meaning, conditions, and counterexamples. When the user brings a choice, compare the concrete consequences directly. After choosing an approach, continue designing, implementing, or reviewing along the current task. A simple question deserves a conclusion with one example.

## Separate the means from the problem

"Add a task queue to the export command." First decide whether the queue is an agreed constraint or the requester's explanation of the problem. Observe one real export. Is the user waiting for the terminal to return, or losing started work when the network drops? Does anyone need report generation to continue after a machine restart? State when the problem appears and who is affected. When current usage already meets the goal, say so, then check whether the proposal has another reason, such as lower maintenance cost.

**Function Analysis** separates the required effect from the way it is produced. If the user only wants the terminal back, running in the background is worth comparing. If the same result must arrive after the connection drops, the task must continue independently and the user must be able to find the result again. If it must also finish after a restart, the system needs enough information to recognize, resume, or redo the work. The last case needs one more answer: whether a retry produces a second externally visible report. Every added responsibility needs a party that depends on it.

Project conventions can constrain the implementation. When every export already runs through an existing scheduler, the choice becomes how to use it. If the constraint conflicts with the goal, show the person who can change the convention one concrete conflict. Separate personal preference, predictions about the future, and confirmed requirements.

A principle points to a consequence worth checking. A pattern offers a method. Experience reports what happened under certain conditions. To apply experience here, check whether the conditions that produced that result still hold. The previous system relied on a queue to cap the number of concurrent reports. That reason depends on resource contention. Find the resource that is actually exhausted this time.

## Compare real alternatives

**Necessary, beneficial, and worth doing** each have their own reference. For the goal, which missing capability breaks the promise? Relative to another approach, which error, work item, or risk disappears? Consider the cost to obtain and keep the benefit, and how far to go now.

Remove the work a mechanism performs while keeping the user's goal unchanged. Find the first wrong result. If the result still holds, continue to the next question: who now makes the decision the mechanism used to make for the user? Reconnect that responsibility with existing capability or a direct approach and replay the same input and failure path. These two counterfactual walks check capability and means separately. If deleting a type breaks every caller at compile time, you have only located what the current code depends on.

Separate continuing the present arrangement (Business as Usual) from the minimum that meets the goal (Do Minimum). The present arrangement includes existing manual work, failures, and maintenance obligations. The minimum must deliver everything already promised. The present arrangement may already suffice. When it keeps the present arrangement despite a breach, state why change is required.

For example, when comparing "let invalid parameters through" with "wrap every parameter in a dedicated value", find a simpler opponent that takes errors just as seriously. Can an existing check be reused, a derivable parameter removed, or a decision assigned to its single consumer? When both candidates start by picking a message queue, return to why a queue is needed. Where required, design a candidate from scratch against every current requirement, then compare it under the actual migration conditions. Differences between candidates must change the results, responsibilities, or costs. More methods appear in [Find alternatives](./references/alternatives.md).

Filter first by **mandatory criteria**. When the contract requires rejecting zero before startup, a candidate that fails after startup is out. If every candidate fails, name the two requirements that conflict or the missing capability. Only someone authorized to change the requirement may accept a different result. Rank qualified candidates by **enhancing criteria**, such as startup time, diagnostic clarity, and places that must be kept in sync.

For **Incremental Analysis**, give the strongest alternative the same inputs, load, maintenance period, and failures. When both A and B beat the present arrangement, what does choosing B cost beyond A? Which additional misuse does it block? If its only benefit is possible support for another engine later, find out which part would actually be hard to change then.

## Let a requirement change the design

Assume `launch(workers: int | None = None)` accepts a positive integer or an omitted value. Keep that starting point and change one condition at a time to see where the choice begins to move.

### From an integer to a controlled value

When callers are responsible for passing a positive integer, trace the call that produces zero. A legitimate empty task, for example, makes `len(items)` return zero. Whether to skip that task belongs to the party that understands what an empty task means. Making the launcher turn zero into one chooses a business behavior on that party's behalf.

If the agreement requires `launch(workers=0)` to raise `ConfigurationError` before starting any process, zero enters the range the operation must answer for. Check every supported startup path. If an existing constructor already raises the agreed exception on time, use it. If the underlying API rejects the value on time and the reason is identifiable, translating the exception may be enough. If the underlying API starts the first helper process before rejecting, move the judgment ahead of the side effect. For a property that holds for every valid result, the test only needs to assert that common guarantee. See [Contract scope](./references/contract.md).

Consider another change. When one entry point performs the check and the next three steps consume the integer inside the same flow, keep passing the value. When several entry points can create tasks independently, every consumer must recheck validity each time. Compare removing redundant entry points, checking at the shared consumption point, and having a controlled constructor return a value that carries the guarantee. If you choose the last, try direct construction and restoring from a historical record. When another path can produce the same value, fix that path first.

### From a fixed parameter to an extension protocol

When a "disabled" requirement appears, first ask whether it only means the upper layer skips this launch. If automatic, fixed, and disabled intentions must all be stored, echoed, and passed across processes, the receiving side must reconstruct three states. When a contract already rejects zero, borrowing zero for "disabled" changes the meaning of old calls.

When two allocation algorithms ship with the program, a direct branch expresses that closed choice. When the algorithm changes independently and the flow only needs a result, passing a function separates that variation. When users must install their own allocation algorithm after release, consider loading, versioning, failure diagnostics, and a lifecycle protocol. Use that condition to explain what extra work a plugin system takes on.

Reverse the case. A product decision offers only one algorithm. Check installed customer plugins, configured names, and the published support period. While the commitment remains in force, keep the required loading and diagnostics and narrow new capability. Once all consumers can be coordinated to exit, there is a reason to return the choice to a direct implementation. Withdrawing an assumption from a discussion is cheap. Revoking a published commitment may require migration. Each of these changes rests on its own grounds; choose by the conditions actually present.

## Put guarantees where they can be kept

Start from one error to prevent. Who first holds enough facts, who controls the effect, which path bypasses the judgment, and what event invalidates a checked fact? Within which boundary must an invariant always hold? Find every operation that can break it, and also check whether previously valid uses remain possible.

For example, calling `get_order(uid, oid)` with two integers requires both sides to agree on argument order. Allowing keywords only makes both sides depend on the same set of names. That is a change in **Connascence**. `get_order(user_id=oid, order_id=uid)` still binds the arguments. If the source already labels roles and the call is type-checked, role types can also expose this misuse. If decoding already reads the order field as a user ID, check the field mapping. Whether this user may act on that order at write time also depends on the ownership relationship at that moment. Changes in coupling and the errors they block are separate questions.

Use the **End-to-End Argument** to see how far a local success is from the result the user needs. A form may show that a name is available, then another user submits first. Final uniqueness is guaranteed by a mechanism that coordinates every competing write. The form check can still save ten minutes of typing and remain worthwhile. If the user was promised exclusive use of the name while filling the form, agree separately on reservation and release.

A convention can assign responsibility. An interface can eliminate a choice. Static checking can stop certain misuse on checked paths. A runtime mechanism can prevent an effect based on current facts. Independent verification can expose a wrong implementation. Distinguish prevention, early feedback, later detection, and recovery first, then compare what each mechanism protects on this path. For the full comparison, see [Establishing guarantees](./references/guarantees.md).

## Trace where complexity goes

Replace `db.fetch_user(id)` with `repository.get(id)`: both are one line. Write down what each caller must do next. If callers still have to determine which record is valid on the business date, choose a transaction, and translate the same errors, maintainers also have another layer to assemble and debug; keep the original query. If three callers must share one effective-date rule and one already misses the cutoff, let `find_user_at(id, date)` take over that decision first.

Look at four things separately. Deleting a redundant parameter derivable from the input may **eliminate** a consistency check. Three judgments handled by one operation are **centralized**. A repository that translates errors is a **transfer**. When the storage format for dates changes and callers still supply only a business date, the decision is **hidden**. Several of these can happen at once. Then try an operation that must update two kinds of records together. If every save commits automatically, callers lose the ability to coordinate a complete transaction. Necessary control is part of the interface too.

To find an abstraction boundary, state one requirement that must change in several places together, then one that should affect only one side. Timeouts and refresh intervals are both written as `int(value) * 1000`. If both follow one fractional-second rounding protocol, sharing that interpretation has a reason. If only the timeout allows omission to mean unlimited, each parameter interprets omission on its own. If intervals later accept milliseconds directly, even the reason for input-unit conversion separates. Occurrence counts suggest comparing instances; the authoritative owner of a rule and its reason to change determine the sharing boundary.

**Overdesign** makes people maintain extra state, switches, and compatibility obligations. **Underdesign** makes callers guess the same result separately and patch the same class of failure. Compare the complete operation before and after the change. In particular, note how much hidden state a reader must remember and where a maintainer must synchronize changes next. For splitting a wrong abstraction or choosing how to share, see [Change and sharing](./references/change.md).

## Decide how much to invest today

Answer three questions separately. What would a greenfield design choose? Which operation or modification does the current state make genuinely expensive? What extra benefit does migrating the existing system give now? Compare keeping the present arrangement, fixing one place, joining a scheduled change, and replacing the whole thing. Contracts and stored data determine what must remain supported during the transition.

Estimate along the next real modification. If an old design forces two maintainers to synchronize one decision by hand every time, that extra work is the interest on technical debt. After introducing a plugin protocol early, even if a second plugin really appears later, every modification in the meantime must account for configuration, loading, and compatibility; that is the cost of carry. Count build, run, correction, migration, and exit work as well. A team that spends this week building a framework delays another deliverable improvement; the best forgone use is the opportunity cost. Hours already spent do not decide today's choice.

Read the total ledger by who actually bears it. Moving a check to callers saves the library maintainer one piece of logic, but every integrator must understand the same precondition and users may see failures only at the last step. Find who holds the fact and who can intervene first, then state what new burden someone must accept. When losses use different units, state them separately. When a hard commitment exists, eliminate violating options first.

Estimate only to the point where the decision changes. Suppose a shared change costs 6 hours, saves 45 minutes per modification, and adds 15 minutes of coordination. The net saving is half an hour each time, so the 12th use breaks even. If 16 modifications are certain within the same maintenance period, coordination of 22.5 minutes per change reaches the break-even point. Asking whether maintainers can coordinate within that time is often more useful than refining code-line estimates. The value that reverses the ranking is the **Switching Value**. When real data supports only a range, compare both ends. For the full account of timing and risk, see [Investment and timing](./references/economics.md).

## Choose the next useful piece of information

State the assumption most likely to overturn the recommendation. Separate agreements, observations, and inferences. When a record arrives, check which version, entry points, and moment it came from. One success shows the result of that operation. To estimate how common an error is, you also need to know how many opportunities existed to observe it. A rare error that leaves hard-to-recover data may still be worth handling first.

**Value of Information** depends on what you can do after learning the answer. If the calendar rejects conflicting reservations at every entry point, current capability may suffice; if it only notifies the operator, another occupancy mechanism is needed. Check the configuration that actually runs first. When behavior still needs distinguishing, consider making two entries compete for the last room. If an existing product rule allows the front desk to assign rooms afterward, confirming that the request arrived may complete the current task.

Change one key assumption and see whether the recommendation changes. That is sensitivity analysis. When several reasonable scenarios select the same approach, the choice is robust to them. If a small deviation reverses it, verify that fact first or choose an approach that is easy to undo. Checking facts, building prototypes, waiting for replies, and delaying other work all cost something. A private rename that is easy to undo can follow existing usage. For a long-lived public link to be sent tomorrow, it is worth checking today whether the path has become a permanent identity.

Verify checkable facts. For preferences or new commitments that belong to someone else, give the authorized person both consequences and your recommendation. When deferring, say what information you wait for and after which step retreat becomes impossible. Complete agreed mandatory checks as required. For how far to investigate, see [Evidence before deciding](./references/uncertainty.md).

## Use engineering principles

Principles direct attention to different costs. [DRY](./principles/dry.md) asks who maintains shared knowledge, and [Rule of Three](./principles/rule-of-three.md) asks whether the cases in hand reveal why they vary. Once a monetary rounding rule is established, it can have a single authority. Tests that exist to catch implementation errors still keep independently derived boundary expectations. The convention is shared; the calculation path is deliberately kept apart.

[KISS](./principles/kiss.md) concerns the total complexity of implementation and use, and [YAGNI](./principles/yagni.md) asks when extra capability would be useful. Using an existing stable ID for a link sent today keeps the option to move directories. Providing a set of configuration and migration protocols in advance for an imagined future directory system is a different investment. Use [leave breathe](./principles/leave-breathe.md) to decide which choices belong to users or maintainers.

Use principles to point out a consequence worth checking, then use facts to justify the action here. When one example settles the matter, state the conclusion directly. When a real tradeoff exists, name the closest alternative, the cost you are willing to accept, and the condition that would reverse the choice. When revisiting an earlier decision, state which premise changed and preserve obligations that still hold.
