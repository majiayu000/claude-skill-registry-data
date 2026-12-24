---
name: subagent-dispatch
description: Use before every Agent tool call and whenever a subagent hits a rate limit. Covers choosing the model tier by decision content, the one-tier-up fallback after a session limit, one worker per worktree, and freezing a shared contract before parallel dispatch.
---

## Always pass a model when dispatching a subagent, chosen by decision content

Never dispatch a subagent without setting `model` explicitly. Choose the tier by how much judgement the task carries, not by how many files it touches:

- A settled change in one or two files: do it inline. No subagent.
- Mechanical breadth (a rename, a sweep, updating many test files, a deletion whose shape is already decided): the mid tier.
- Design judgement, an unknown blast radius, or a long gate cycle worth keeping out of the orchestrator's context: the top tier, chosen deliberately.

**Why:** omitting `model` inherits the session model, so the workers and the conversation orchestrating them draw on one budget, and one limit stalls every thread at once.

**How to apply:** decide the tier before writing the brief, and if the answer is "I could just do this", do it. A worker executing an already-written spec is doing mechanical work whatever the diff size, because the spec holds the decisions. Put the file paths, line numbers, and already-verified facts in the brief so the worker does not re-explore them: writing the brief is most of the thinking. Reuse a live worker by messaging it when the work lands in files it already holds, rather than spawning a peer into the same files.

## A rate-limit fallback goes one tier up, never to the session model

When a subagent dies at a model session or rate limit, re-dispatch the replacement on the next model up the standard chain (small to mid, mid to top). Never re-dispatch it on the session model, and never drop a tier as the recovery.

**Why:** the session model is the orchestrator's own budget and the most expensive seat, so burning it on worker tasks risks stalling the whole session.

**How to apply:** the failure notification names the model that hit the limit; pick the next tier up and re-dispatch with the same brief and the tree state the dead worker left. This governs replacements, so do not kill a still-running agent to apply it. Message the dead agent once the window resets and it resumes with its context. Waiting for the reset is the last resort, only when the whole chain is exhausted.

## One worker per worktree, and freeze a shared contract before dispatching in parallel

Two subagents must not work in one checkout at the same time. Give each its own worktree (`isolation: "worktree"`) and merge the results, or run them in sequence. When two halves of one change share an API, either dispatch them sequentially, or have the owning half publish the regenerated contract first and start the second from it.

**Why:** parallel workers in one tree collide on build output, dependency directories, and dev-server locks, and each sees files in `git status` that are not theirs, which is one careless `git add -A` from committing a peer's half-finished work. A consuming half that finishes before the contract half changes reports green against a stale contract, so "all gates pass" is true and stale at once.

**How to apply:** parallel means independent surfaces. Stage by path, never `git add -A`, whenever another worker is live in the tree. Re-run the dependent half's gates after the contract half lands, and regenerate any checked-in generated types yourself before committing. Ask workers for targeted tests while they iterate and one full run at the end, and run the final full gate yourself before committing. Ask for the failing test to be written first rather than a proof afterwards, or a worker will implement, then sabotage a copy to watch it fail, then restore it, for several times the tool calls.
