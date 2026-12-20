---
name: unblock
description: 'Use when a task, run, build, gate, or blocked backlog item is stalled on an obstacle, claimed blocker, dependency, or missing prerequisite and must be diagnosed and cleared to a real next action. Not for general root-cause code debugging (use grill-core), finishing an unblocked backlog (use do-it-now), or settling an unproved factual claim (use no-excuses).'
---

# Unblock

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Clear a stalled task, run, gate, or blocked item by proving whether the obstacle is real, removing every authorized local impediment, and reducing any genuine external wall to the smallest concrete action that unblocks it. Most claimed blockers are stale state, an uninspected error, a wrong command, or a satisfied dependency; treat every reported blocker as a hypothesis until observed on the current tree or state.

## Scope and authority

Unless the request specifies a hosted operation, writes stay local and reversible inside the current assignment's authorized paths (build/config repairs, local dependency or task-state reconciliation, and reproducible local unblock steps), with version control or undo as rollback. Ordinary reversible local repairs inside that scope proceed on live evidence with no second routine prompt.

Never bypass host approval, security controls, payment or credential requirements. Never disable a lint, skip a required check, fake a receipt or raise a budget without independent proof and explicit approval.

For a requested reply on the named stalled item, load `references/routine-writes.md`. Verify the live dependency and discussion, then post the evidence and read back the author, item and text without another prompt. This does not reopen, relabel or close an issue. Ask separately before any tracker state change or new filing. Verify each authorized change against the exact item and resulting state. External assessments require approval. Keep destructive, paid and sensitive changes outside routine work.

## What you need

- The stalled unit (required): the blocked task, failing gate, hung command, stuck PR/issue dependency, or error state.
- Current context (as available): the last observed error, active plan or task list, repository state, and any stated constraints or prohibitions.

If no stalled unit is named and none is visible in the active session or working tree, ask one question naming what is blocked and stop.

## Verify the blocker first

Never accept a stale status label, old log, or prior summary as proof that work is still blocked.

1. Inspect the live state of the stalled unit: current tree, actual error output, process or lock state, tool versions, environment, and declared dependencies.
2. Check whether the blocker has already cleared (a prerequisite landed, a dependency closed, a lock released, or a path moved). If it already cleared, record the live evidence and transition the unit straight to ready.
3. Classify every remaining obstacle into exactly one class before acting:

| Class | Meaning | Authorized move |
|---|---|---|
| `stale-status` | Prerequisite or dependency is already satisfied in live state | Record live proof, clear the stale blocked state, and resume or hand back ready |
| `local-fixable` | Broken local path, env, stale cache, wrong invocation, or reversible in-scope defect | Repair the cause locally and re-run the blocked operation to prove it passes |
| `dependency-chain` | Blocked on an in-scope upstream unit or ordered prerequisite that has not run yet | Identify the exact root upstream unit, surface any cycle immediately, and clear or order the upstream first |
| `decision-gap` | Ambiguous product intent, conflicting constraints, or unchosen boundary cut | Narrow to one concrete question with the options and trade-offs; never guess past a boundary |
| `authority-or-external` | Missing credentials, network access, paid quota, host-mandated or consequential human approval, or out-of-scope external dependency. Same-scope remote reconciliation of the named unit is not this class. | Finish all independent unblocked work, then emit the minimal unblocking handoff |

Stop and report a dependency cycle immediately with the exact cycle path; never spin on circular prerequisites.

## Clear every reachable obstacle

Work from the root obstacle outward, one concrete change at a time.

1. For `local-fixable` obstacles, trace the exact failing mechanism (missing pin, conflicting env var, broken relative path, lock contention, dirty prerequisite) and apply the smallest reversible repair inside authorized scope. Re-run the exact previously blocked step and observe its real exit code and output; a clean related command does not prove the blocked step now runs.
2. For `dependency-chain` obstacles, trace prerequisites to the first unblocked upstream unit. If the upstream unit is inside current authority, unblock or run it; if it belongs to a separate tracker or hosted issue set, verify live dependency states across all pages before any status or label change. Report the evidence in scope. Do not treat a reply as authority to change tracker state.
3. When clearing one obstacle exposes a second, classify the new obstacle fresh rather than looping on the same failing command. Never repeat an unchanged command expecting a different result; each attempt must change a verified input or test a new hypothesis. Cap unproductive retries at two distinct hypotheses before escalating to `authority-or-external` or `decision-gap`.
4. Continue all independent unblocked work in parallel or after isolating the wall so one genuine blocker never stalls unrelated deliverables.

## Narrow an immovable blocker

When an obstacle genuinely sits in `decision-gap` or `authority-or-external`, leave no vague complaint. State the smallest action that removes the wall:

- Exact blocked unit and which downstream items depend on it.
- Live evidence checked and the distinct local attempts already exhausted.
- The single missing prerequisite, decision, credential, or host-mandated or consequential approval required to proceed (for a human step, state the exact command, target, or choice). A routine reply is not a blocker unless a required check fails.
- What independent work already completed or remains runnable now.

## What you hand back

Return one concise report with:

- Status: `unblocked` (blocked step re-run and observed passing, or stale blocker cleared with live proof), `partially-unblocked` (independent work advanced or partial chain cleared; named wall remains), or `blocked` (verified `decision-gap` or `authority-or-external` wall after live inspection).
- Classification of each inspected obstacle (`stale-status`, `local-fixable`, `dependency-chain`, `decision-gap`, or `authority-or-external`) with live evidence.
- Exact local repairs applied and the re-run command plus observed outcome, or the single concrete unblocking action required from the human.
