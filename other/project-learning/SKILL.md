---
name: project-learning
description: Recovers decisions and outcomes and turns them into lessons with conditions for reuse. Use when asked "what should we do differently next time", "how did we get here", or "which past lessons apply". Not for a routine status recap, handoff, or explanation of the current work.
---

# Project learning

Recover what experience can change about today's or the next project's decisions. Keep the question, date range, and authorized sources in view. A retrospective can propose standing guidance for adoption. Updating memory, instructions, shared policy, or review rules requires scope that covers that change.

## Settings and inputs

On every invocation, read `.claude/shipyard/project-learning.md` at the project root if it exists. Consult [references/overlay-example.md](references/overlay-example.md) for its fields. Follow the current request. Default to the requester as the reader and the authorized material supplied or referenced for the task. Use the available evidence when there is no project root. Treat source pointers as leads within the existing access and scope.

Choose the smallest useful mode. **Capture** one decision and outcome. **Reconstruct** a history of turning points and gaps. **Synthesize** reusable lessons across cases. **Retrieve** only lessons that could change the current action. Combine modes when the request needs it.

## Steps

1. **Find the relevant record.** Start from the decision or question. When tracing history, follow relevant references to predecessors, parallel efforts, discarded paths, and owner decisions within the authorized scope. Distinguish direct ancestry, borrowed ideas, and overlap. Record where reliable evidence starts and use a date, revision, or named record to locate each turning point. A copied file's timestamp alone cannot date a decision.
2. **Reconstruct what people knew then.** Record the intended result, alternatives, choice, evidence available at the time, later outcome, and what changed the next move. Distinguish requests, proposals, deliveries, verified results, and acceptance. Include successes worth repeating. When accounts disagree, check revisions, conditions, chronology, and claim type. Decisions establish choices and preferences. Measurements establish observations under their recorded conditions. Preserve unresolved accounts and show which conclusion they affect.
3. **Write and test the lesson.** State when to try an action, why it may work, what to check before relying on it, and what would reopen it. Locate the strongest evidence and explain the confidence basis. Look for a contrary case and compare mechanisms, operating conditions, and consequences of being wrong. Preserve separate conditional lessons when the conditions justify different actions. Suggest a local check when an explanation or its transfer remains uncertain. A single failure can refute a universal claim without establishing a cause. Keep private source-project details out of portable guidance. Transfer the mechanism and its limits. Use an approved alias or a local evidence locator only where the audience may access it.
4. **Keep the history usable.** Mark a lasting lesson as candidate, supported within scope, disputed, or superseded. If evidence changes a lesson, preserve the earlier context and point to one current account and the superseding evidence. Apply corrections to the affected claims. Revisit when a relevant constraint, tool, material, or audience changes. Add an owner or review date when it helps. Put durable notes in the established project medium when requested and authorized.

## Output

Lead with what the reader should do differently or the most useful supported conclusion if this is a history. Add the evidence needed for the selected mode. Before handing off, check that causal claims match the chronology, durable lessons name their limits, and material gaps or competing accounts stay visible. Correct what the sources can settle and label the rest.

Example. A workshop started late after a display failed to connect. A candidate lesson is to check unfamiliar display connections in the actual room before a timed session. The connection log supports the observed failure. A session without slides has different needs. A later record showing that the room opened late would reopen the explanation.

Close with one `next:` line suggesting a concrete action or a reason to stop. The line is a handoff suggestion.

`next:` bring the applicable lesson into the next relevant decision, suggest experiment-design when a local check could resolve a consequential conflict, or stop after capture when no decision is pending.
