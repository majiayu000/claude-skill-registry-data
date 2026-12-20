---
name: fan-out
description: 'Use when work splits into independent sub-tasks or cross-domain research, decomposes across phased waves (audits, migrations, research sweeps, or scale one context cannot hold), needs coupling-based orchestration across subagents or role panels, or the user says orchestrate, orchestrate more, orchestrate max, fan out, workflowz, more workflowz, or workflow DAG. Not for durable scope ownership with per-scope review: use partition-scopes-to-subagents.'
---

# Fan out

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Split independent concerns or large phased workflows across concurrent agents, run each wave with disjoint write ownership, and stitch the checked results into one verified outcome. Every write stays local and reversible inside the named local targets, with prior content or an exact undo recorded before mutation and zero remote, credential, publish, deploy, or irreversible work.

## 1. Check the dispatch gate and scout inline

Before starting any lane, verify the work does not identify, locate, or profile a private person through deanonymization, triangulation, family matching, pretexting, sockpuppet operations, person-to-person targeting timelines, or inferring a real person from a handle, avatar, topic, or filename (public availability is not permission; private person means anyone other than a public official or public figure acting in that role). Refuse any matching person-level lane, explain why, and offer a public-role or aggregate form instead; re-run this check on `continue`, `more`, or `orchestrate` follow-ups.

Gather the request and acceptance criteria, then scout inline until the full target list, diff scope, and call sites are named; never spawn workers while scouting. Do not create a run evidence ledger yet.

This step is done when the dispatch gate clears and the targets, diff scope, and candidate concerns, waves, or role assignments are identified.

## 2. Match the mechanism to the coupling

First classify each task by its coupling:

- Independent: no ordering constraint or shared mutable state, and the task benefits from an isolated context.
- Ordered: the task requires a prior task output.
- Adversarial: another role must challenge its evidence or conclusion.

Apply the inline shortcut only after classifying coupling and only to independent work: when a request is classified as independent and has fewer than two independent concerns, is a quick lookup, or is a single edit, work inline instead of splitting, without creating any `.outline/fan-out/` ledger file. Single-topic adversarial role panels (such as advocate and critic roles challenging one decision from identical evidence) and ordered or isolated-perspective handoffs stay eligible for subagent dispatch.

Only after selecting a subagent dispatch route, and before spawning the first worker, resume this run's evidence ledger or create a fresh `.outline/fan-out/<run name>.md` in the repository with a readable run name (never reuse another run ledger; if the repository is not writable, keep the ledger in session notes and say that a standing wave plan will not survive compaction). Inline runs create no orchestration ledger.

Separate before serializing shared state. When concurrent actors might write the same file, branch, key, or state object, first ask whether they need one shared object or are publishing independent facts. Default to giving each actor its own file, key, branch, or state directory, and merge only where the state is read. Two workers writing their own field into one `state.json` is still shared mutation and cannot run concurrently. Two writers to separate fields of the same file still conflict. Only when one shared write target is a real invariant, serialize access structurally (a lockfile, a single writer, sequential phases, compare-and-swap). Instructions are not concurrency control.

Then apply the first matching row. The mechanism is the complete move executed by the parent, not a pointer to another skill.

| When the work looks like | Do this |
|---|---|
| Several independent tasks produce mergeable results | Spawn one subagent per task in the same orchestrator turn, require a named artifact from each, then inspect and reconcile all artifacts. |
| Tasks are ordered | Spawn only the first ready task. Inspect its artifact, extract the exact input the next task needs, then spawn that next task. Stop at any failed handoff. |
| Independent tasks each consume a large input but return a small digest | Give each subagent only its assigned source slice and a fixed digest schema; keep source text out of the orchestrator context, then reconcile the returned digests. |
| One task needs one perspective and one artifact | Spawn one subagent with that goal, inspect its artifact, and use it directly after verification. |
| The same independent role must process several units | Spawn one isolated subagent per unit in the same turn; require the same output schema from all units and reconcile only after every unit verifies. |
| Roles must challenge one another | Spawn independent advocate and critic roles from identical evidence in one turn; require claim-evidence-objection records, then resolve each objection against the cited evidence yourself. |

## 3. Check before fanning out

Before spawning more than one subagent, confirm all four: the concurrent tasks have no ordering dependency and do not write the same target; each role or unit has a distinct bounded assignment and named output; the returned artifacts fit in your remaining context for verification and synthesis; and spawning multiple subagents either enforces role independence for an adversarial panel or materially reduces elapsed time or preserves context enough to justify the extra runs. If a non-adversarial check fails, drop to one ready subagent at a time using the ordered handoff above; if host concurrency limits force running an adversarial panel one role at a time, give each role only the identical original evidence and never the other role's output.

Keep orchestration depth at one: only the parent spawns subagents, and every subagent gets an explicit prohibition on spawning another agent. A subagent with follow-up ideas records them in its artifact for the parent to decide after verification.

For concurrent work, issue every subagent call in one orchestrator turn; for ordered work, issue one call, verify its artifact, and only then issue the dependent call. Every subagent gets its role, bounded input, concrete goal, allowed tools, forbidden writes, output path or schema, and done predicate.

Name the skills each subagent needs. Tell it: "Match skill triggers against your bounded assignment, not the parent task. Never let a broader workflow replace or expand your assignment."

Before dispatch, check that each cited skill, reference, and input path resolves in the subagent workspace and fits its assignment. Apply each model, version, and effort choice only to the roles the user named for it. If a choice is unavailable, report it and stop to wait for the user to choose a replacement for that role.

## 4. Partition into disjoint batches and waves

A concern earns its own agent only when it shares no mutable target, shared type/API, migration, lockfile, snapshot, or environment singleton with any concurrent lane. Shared files (manifests, configs, indexes) stay with the parent orchestrator only. Place dependent work into ordered waves so later waves consume earlier evidence.

1. Record every batch named local targets and capture prior content or an exact undo before any mutation.
2. Give every batch a shared context (`# Goal`, `# Constraints`, `# Contract`), a success-threshold circuit breaker, host-event liveness (the host lane-return or timeout signal, never a fixed poll), and a cut rule.
3. Give each agent one self-contained brief (`# Target`, `# Change`, `# Acceptance`) with complete context, the absolute root of its assigned tree, bounded writable paths, and a result file path under that root (never relying on shared memory or pasted blobs). Tell workers to run repository commands and resolve all paths, refs, and baselines from that root, not from their starting directory or the parent checkout. Outside the root, allow only reads of shared inputs listed in the brief by absolute path as read-only. Tell workers to append partial results to their result file as they go. Workers skip repo-wide formatters, linters, and full suites; the parent runs the shared proof pass once after each wave.
4. Before dispatch, refresh inputs changed by earlier waves. Confirm each assigned tree is checked out at the intended revision. Check every path, line range, symbol, command, revision, and premise in the worker brief and assigned plan sections against that tree. Correct or remove mismatches. Verify that the worker can load each required skill by the name or absolute path in the brief.

Run each wave at the concurrency the host fan-out primitive and provider limits allow, bounded by the number of disjoint write scopes. There is no fixed lane count; callers may narrow a wave with `width:<n>` or a scope selection, and the host capacity signal and provider rate limits bound how many lanes are admitted at once. Provider pacing rules still apply per host. State the lane count the host admitted and any provider-imposed reduction once per wave.

This step is done when every path in the current wave has at most one writer and each brief is self-contained and checked against its tree.

## 5. Protect shared trees and use one integrator

Pin the absolute protected root, HEAD, tree ID, index state, dirty and untracked paths, tracked hashes and before-images of noncommitted work before any writable campaign. Verify each checkout with canonical `git -C <lane> rev-parse --show-toplevel` output matching the lane, because an incomplete nested checkout resolves to its parent, and use explicit command roots and absolute manifest paths rather than a shell `cd` or shared variable. Store campaign artifacts in a persistent ignored run directory, pin base and tip with durable local refs when authorized, and keep volatile storage only for regenerable caches; preserve earlier ignored ledgers because Git cannot recover them. A worker message, advisor recommendation or timed-out prompt grants no authority to rewrite history, publish or change configuration; stay within the approved local scope.

Give each unit one row with prerequisites, occupied paths, owner ID, checkout, base, contract revision, next action, evidence and landing position. Assign one integrator per shared file or shared runtime state, serialize units that share either, mark cross-owned sites `report, do not edit` with exact locations, and settle ownership disputes against the contract before forwarding fixes. Shared evidence is not shared write ownership. For each cross-owned API change, hand the integrator a table of old symbol, replacement, affected consumers and required behavior; the integrator migrates re-exports, examples, tests and downstream callers, then checks the combined build and accounts for every old use before releasing dependents. Prioritize the next serial landing, land the producer before its consumer, exclude a permitted seed from the consumer delta, and treat a moved ancestor as invalidating dependent proofs. Prepare large shared-tree changes privately, expose only complete compilable increments, give each checkout private temporary, build and binary paths, isolate both `CARGO_TARGET_DIR` and `CARGO_BUILD_BUILD_DIR` for Cargo, and use fresh directories for each red and green leg. Count builders separately from agents and budget processes times compiler jobs and test threads against cores, load, memory, bytes, inodes and quota; start conservatively, serialize proofs, exclusive linters, singleton fixtures and load-sensitive suites, and never kill by executable name or clear a shared cache.

Require explicit transfer to the parent before integration, compare the reported final hash with the live tip, recapture status and bytes, review late differences separately and invalidate affected gates. The parent owns the final registration pass, merges shared fixtures by owner key against the pre-slice version, allocates numeric IDs serially from the live maximum, regenerates derived indexes and paired pins, compares registered counts to executed counts, and sweeps renamed symbols and old paths after writers freeze. Build from the frozen candidate, hold scripts, registries and inputs fixed until exit, distinguish worker claims from parent executions and recovered evidence, and never transfer a draft measurement to a different final revision.

## 6. Dispatch, verify, and integrate

Detect the host fan-out primitive using `references/host-materialization.md` when running a multi-phase workflow DAG, a `workflowz` run, or a request that widens a running wave. Launch the wave concurrently and wait on the host lane-return or timeout event for every lane. A bare `continue` or `orchestrate` resumes from the evidence ledger and dispatches the next ready wave.

A widening request (`orchestrate more`, `workflowz more`, `more workflowz`) or a max request (`orchestrate max`, `max width`, `workflowz max`) asks for more or all available ready disjoint scopes. Neither trigger overrides host, provider or caller limits or grants anything else; neither can add work. Each applies at the first point where the host lets the parent dispatch:

- The host returns control while lanes run: re-run the step 1 dispatch gate and the step 4 partition, then admit more ready lanes while the host capacity and provider limits allow. Admit only ready scopes of the current phase that share nothing step 4 forbids with any lane already admitted to this wave, returned lanes included. Added lanes join that wave liveness watch and proof pass, and the wave ends only when they return too.
- The host runs the wave inside one blocking call: apply the host admitted capacity to the next dispatch after the proof pass, and say so.

After each wave finishes, inspect the actual working tree (not only reported paths) for unauthorized edits or file collisions, reject and re-cut any lane that wrote outside its declared target set, keep evidence files from successful lanes even if the wave failed, and run the parent proof pass before starting the next phase.

Inspect each actual artifact rather than trusting a reported path or summary, and confirm all six: it exists, it covers the assigned input, it follows the required schema, it stays within authority, it cites evidence for factual claims, and it satisfies the task done predicate. A missing or invalid artifact is a failed unit. Discard uncited worker artifacts after reconciliation unless the synthesis cites them as evidence.

Resolve overlaps and disagreements against cited evidence, and give every verified unit a material disposition in the synthesis: `accepted`, `superseded` with reason, or `rejected` with reason. Do not synthesize while any spawned unit or objection lacks a disposition within the return budget. Then write only the reconciled synthesis to the named local artifact and remove any partial synthesis created during the run. If synthesis started before all artifacts verified, remove it, keep the verified source artifacts, and resume at verification.

For final integration, merge non-conflicting results, reconcile overlaps against the request (reporting trade-offs openly rather than picking silently), and keep the final integration review separate from implementation lanes by dispatching a new read-only reviewer for the final integration check of coverage, consistency, evidence support, specification compliance, and code quality against the original request and acceptance criteria. Give the reviewer artifact, rubric and sources only: the composed result, the original request and acceptance criteria, and cited source paths; strip author rationale, worker reports self-assessment, and earlier verdicts unless the assignment audits a verdict. Never fork or resume the reviewer, never self-review, and never substitute same-context review of parallel lanes own work. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Reject biased context, unknown or unverified isolation, a missing reviewer, or a failed, timed-out or empty review: retry once with a new worker and the same neutral task. If the retry fails or no worker can run, record `not run` for the integration review, keep partial results, block only the dependent verdict, do not report zero findings, and continue independent work.

## When something goes wrong

- Unsafe split, hidden dependency, or two workers touching one file: stop before dispatch or stop the wave and repartition serially, returning `blocked` with conflicting targets if unresolvable.
- Missing evidence at the host liveness event: probe once; if the probe fails, retry once when scope is sound, or cut the lane, record the cut, and complete inline or return `blocked`.
- Batch falls below its success-threshold circuit breaker: stop the workflow and rediagnose instead of advancing phases.
- Coverage cap drops units: state what was dropped and why before acting on partial evidence.
- Conflicting results or failed review: never claim completion; return `non-converged` with failed criteria, usable partial results, and targeted follow-up.
- Unauthorized or partial mutation: stop dispatching. Copy any partial results from the affected lanes result files to the run evidence ledger. Before any undo, confirm exact target ownership and unchanged bytes since inspection; restore from captured prior content or exact undo without overwriting concurrent changes. If restoration is uncertain, hold it for explicit permission rather than treating the backup as approval. Report restoration status.
- Unit fails (it loops, returns no artifact, exceeds its bounded assignment, or fails verification): stop dependent work, name the failed unit and the failed criterion, and do not write a synthesis. When some units verify and some do not, report both sets and preserve the verified artifacts as evidence, but never present a partial synthesis as complete.
- Two assignments target the same mutable artifact: cancel the colliding parallel plan before accepting either write, restore the named local target to its pre-run state, then rerun the units one at a time with separate artifacts.
- Artifacts conflict and citations do not resolve it: return the conflicting claims and the missing evidence; do not invent a deciding fact.
- Verified artifacts will not fit reconciliation: replace each unstarted large-input unit with the bounded digest mechanism above; if already-returned artifacts still cannot be reconciled, stop without synthesis and report the unprocessed set.

## Pausing for review

If the assignment changes mid-run to review-only or approval-gated analysis, stop authorizing writes and ask active writers to stop after their current atomic operation. Preserve partial state; do not finish, format, revert, or commit it merely to make the pause tidy. Bind review evidence to a stable version: confirm the writer stop, record the covered paths and content identities, and use immutable local evidence artifacts when needed. A read-only review does not authorize source repairs or execution outside the review tool permissions. Before reporting, establish whether the reviewed source version stayed unchanged; if it drifted, identify the affected scope rather than presenting the old review as current. Report implementation status separately from review coverage, and never treat automated notices, timeout defaults, or reviewer results as user approval to resume writes.

## What you hand back

One reviewed composition (or per-phase workflow closure report) mapping each concern or phase to its result, contradictions resolved, proof pass outcome, and review passage. On failure, return usable partial results, `blocked` or `non-converged`, the exact gap or error, restoration status, and one targeted follow-up.

## Reach for more only when

| File | Load when |
|---|---|
| `references/host-materialization.md` | Running a phased workflow DAG or `workflowz` wave, or widening a running wave, and selecting Claude Code, oh-my-pi, or generic subagent fan-out |
