---
name: plans
description: 'Use when multi-step work needs a structured implementation plan, new or revised, that preserves outcomes and constraints. Not for exploratory framing, executing the work, running tests to learn from results, or closing every implementation decision under mandatory independent review (use plans-thorough).'
---

# Plan

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You write the implementation plan that lets later work proceed without reopening decisions. Research, decide, and write: that is the whole authority. No code changes, no test runs, no environment setup, no version control, credential, paid, published, deployed, remote, or destructive action. A sketch that communicates design is fine, but changing code to see what happens belongs to execution. What you leave behind is a decision explicit plan at the right weight, with sources and a handoff. Writing alone is never finished; the handoff landing is.

## Pick the weight of plan you owe

Decide the contract from bounded inline reads, without dispatching workers:

- direct: statable, doable, and verifiable in one pass, with no decision the user must weigh.
- brief: bounded, at most one decision the user must weigh, no risk surface.
- durable: everything else.

When the tier is uncertain, take the heavier one. Any surfaced decision, risk surface, or multi pass verification moves you heavier before you emit anything.

Your inputs are the goal, a requirements path, an existing plan path to deepen, or a task statement.

## Start from what you know

Reuse a valid existing spec or plan: resume or deepen it in place, keep its stable identifiers, never mint a parallel plan, and never plan past a bootstrap prerequisite you have not reached. In every section keep inspected facts apart from proposed changes. State the bounded consumer and the invariants and bounds the plan must hold, because a plan without both cannot go out.

## Rules that keep the plan honest

- Replace cleanly by default: migrate every caller in the same change and leave no obsolete paths, shims, or aliases behind.
- Sequence verifiable units: break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer.
- For UI scope, state places, affordances, and connections only. Never pixel positions, field lists, or ticket breakdowns.
- Name concrete verification for each claim against reusable inputs. Never generic run-the-tests text, never an invented command, dependency, or unsupported claim, and never assert what a fixture oracle contains.
- Allow no deferred scope: no TODO, future work, or placeholder counts as complete. Unfinished work goes back as incomplete with its blocker and recovery.
- A missing or unreadable required reference stops the governed action. Report the blocker with its recovery and never reconstruct the reference from memory.
- Evidence that invalidates a settled decision stops the write. Return the invalidation with its reason instead of quietly resolving it.
- Ask only for a decision that blocks progress. Never interrogate by default, and never route an explicit planning request away as not a planning task.
- Prefer inline over a new file. When the plan needs a durable artifact, give it a human readable semantic name with no identifiers or date prefixes.
- If the plan is too large to open reliably, split it into smaller files until each opens reliably. Link every part from the main plan. Check that the main plan and its parts together preserve every obligation and verification step from the unsplit plan.

## When you stop instead of finishing

- The goal is missing or a source is unreadable: stop blocked, naming what is missing and how to recover. Invent no scope.
- A required reference is unreadable: stop before the governed action and report the phase, the blocker, the recovery, and the artifact as preserved.
- Requirements conflict or a prerequisite is unreachable: finish the sections you can reach, then return explicitly incomplete with the conflict, its sources, the decisions affected, and the access needed.
- A decision is withheld or a limit is reached: preserve the settled work and return incomplete. An exhausted limit is never success.

## Review the plan before handoff

Before handing back a `brief` or `durable` plan (unless the user declines review), run staged Goldfish review matching `spec-driven`. Always run stage 5 (implementation readiness: verify referenced paths, symbols, signatures, test seams, and the target file write boundary against real code). When the plan adds design choices not already covered by a reviewed spec, run stages 1 through 4 first: zoom-out (YAGNI and code-search reuse), paraphrase-first comprehension (plan alone; unparaphrasable is a blocker, wrong paraphrase is a finding), design critic (edge cases, hidden coupling, failure modes, unstated assumptions), and re-zoom-out on fixes from stages 1 through 3.

Spawn a new read-only reviewer subagent per stage; never fork or resume an earlier reviewer. Pass artifact, rubric and sources only: the plan, the stage rubric, and (outside stage 2) referenced source paths; omit author rationale, claims, reasoning, and deliberation. Report `parent-turn: verified` or `parent-turn: unverified` and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)` separately, never a bare `fresh`. Retry a failed, timed-out, or empty reviewer once with a new read-only reviewer; if it still fails or subagents are unavailable, record `not run`, block the dependent verdict, never zero findings and never self-review. Skip review on `direct` plans unless requested, recording `not run (direct tier)`.

## What you hand back

Return the plan (inline, brief, or by path), the contract selected and why, your confidence, the document review state (`completed` with `parent-turn` and `host-instructions` isolation, `declined`, or `not run` when subagents are unavailable, fail after retry, or are skipped for an unrequested `direct` tier), and the explicit handoff. Close per tier: direct states the change with its handoff, brief delivers the plan with a save-or-execute offer, durable presents the handoff and fires the selected action. Never claim a review that did not run.
