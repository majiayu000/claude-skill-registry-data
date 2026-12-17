---
name: agent-sdlc-audit
description: "Reinvent a repository's SDLC so coding agents ship reliably without a human babysitting every attempt: grounded audit of the codebase agents inherit (viral anti-patterns, suppressions, error-prone APIs), hands-and-eyes self-verification paths, selective formal-verification and property-testing targets, agent-rule audit with ablation tests, and one small high-trust feedback loop — then execution rules that push every recurring correction up the inverted pyramid into architecture, types, lints, and CI. Use when agents keep making the same mistakes, review comments repeat, the repo feels hostile to agents, or someone asks to make the repo agent-ready. Not for one-off cleanup (code-cleanup), gate setup alone (project-quality-gates), or the ongoing evidence loop (agent-knowledge-loops)."
license: MIT
related_skills: [agent-knowledge-loops, code-cleanup, project-quality-gates]
---

# Agent SDLC Audit

Treat the repository like a commercial kitchen: engineering judgment lives in
the environment itself, not in a person standing over every attempt. The
codebase is the memory future agents inherit. Verification tooling is their
hands and eyes. Mechanical constraints beat repeated review comments, every
time.

Adapted from Eric Zakariasson's prompt
([source post](https://x.com/ericzakariasson/status/2132605256504955043)).

## Inputs (optional — infer from the repo when blank)

- Recent agent mistakes or recurring PR review comments.
- High-churn features or painful subsystems.
- Mode: `audit-only`, `audit + propose plan, then wait` (default), or
  `audit + implement highest-leverage quick wins`.

## The inverted pyramid of constraints

Push every recurring correction as high up this hierarchy as it will go,
strongest first:

1. **Code architecture and APIs.** Make the right approach natural and the
   wrong approach hard or impossible to express.
2. **Static analysis, types, linters, CI gates.** Mechanically reject
   precisely defined anti-patterns.
3. **Agent rules and skills** (`AGENTS.md`, `.cursor/rules`, `CLAUDE.md`,
   etc.). Advisory prose for genuine judgment calls only. It can be ignored
   and it rots.
4. **Human review comments.** Ephemeral and unscalable. A recurring
   correction must never be left here.

## Phase 1 — grounded repository audit

Inspect the actual codebase, git history, CI and lint configs, dev and test
setup, and existing agent instructions before recommending anything. Cite
concrete file paths, counts, and examples. Generic advice is a failed audit.

### 1. Shape the codebase agents inherit

- **Find viral anti-patterns.** Search for lint, compiler, and type
  suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`,
  `@ts-nocheck`, `#[allow(...)]`, `# noqa`, `type: ignore`, and friends),
  legacy workarounds, and error-prone APIs that an agent will copy from the
  nearest file and spread. Count them; a suppression with forty copies is a
  pattern, not an accident.
- **Trace recent mistakes to their source.** Use the supplied mistakes, or
  recent reverts and fixup commits in git history. Read the neighboring
  files an agent would have opened and name the existing pattern or API that
  led it astray. Fix that root example before adding any new instruction —
  a rule layered over a bad example loses to the bad example.
- **Find foundational cleanups.** Name the top 3–5 old patterns a senior
  engineer with a feature-free week would delete, replace with a cleaner
  API, or ban via a new lint or CI rule.

### 2. Give agents hands and eyes

- **Audit runtime feedback.** Find where agents are a brain in a vat: able
  to edit code and guess, but unable to launch the software, reach the
  changed behavior, and observe real results.
- **Design one concrete verification path.** Pick one high-churn feature or
  subsystem and specify how an unfamiliar agent runs the app, navigates
  directly to the feature, and captures reviewable evidence. Prefer a
  small driving CLI plus a concise feature/entry-point map over walls of
  prose instructions.
- **Match evidence to the domain.** Say what counts as convincing proof
  here — user-flow video or screenshots and performance traces for web/UI,
  golden input/output fixtures for compilers and pipelines, post-deploy
  telemetry and observability queries for distributed services. "Unit tests
  passed" alone is not evidence for user-visible behavior.

### 3. Selective formal verification and property testing

- Scan for state-heavy flows (sync, notifications, billing, auth,
  distributed workflows) and intricate core algorithms where subtle bugs
  slip past ordinary unit tests.
- Explicitly skip simple CRUD and UI code where lints, unit tests, and
  runtime checks are cheaper. Formal methods everywhere is its own failure
  mode.
- For the best 1–2 candidates, propose a layered approach that fits the
  stack: property-based testing; TLA+, Alloy, or P for state machines and
  async flows; Kani or Verus for Rust, CBMC for C, Dafny, or Lean, Rocq, or
  Isabelle for core algorithms. Note where a visual statechart rendered
  from the user's perspective would let engineers review behavior alongside
  runtime artifacts.

### 4. Audit and ablate agent rules

- Inspect every agent instruction file (`AGENTS.md`, `CLAUDE.md`,
  `.cursor/rules`, skills, prompt docs).
- Flag instructions that are stale, contradictory, reference deleted code,
  or duplicate what types or linters already enforce.
- Separate rules that should be promoted up the pyramid (API refactor, lint,
  CI rule) from rules that genuinely need prose judgment.
- Pick 1–3 high-cost or questionable rules and propose a concrete ablation
  test: representative tasks run with vs. without each rule, measuring
  whether output measurably improves. If it does not, declare bankruptcy
  and delete the rule.

### 5. One small, high-trust feedback loop

Design a minimal, observable end-to-end loop, in one of two shapes:

- **Triage-to-evidence:** ingest a bug or feedback report, have an agent
  reproduce it through the verification harness from section 2, propose a
  fix with reviewable evidence, and check post-release signals.
- **Narrow autonomous lane:** one low-risk internal tool or bounded
  subsystem where agents carry work end-to-end through release.

Either way, define the meta-loop: how recurring agent failures feed back
into deleting bad examples, tightening APIs and CI checks, and upgrading
verification tooling, so tomorrow's agents start in a better codebase than
today's did.

## Phase 1 deliverable

A concise, file-referenced report covering sections 1–5, ending with a
prioritized shortlist of the top 3–5 concrete tasks to execute first,
ordered by leverage vs. effort. Then ask which slice to start on — unless
the mode says to proceed. Do not implement in `audit-only` or
`audit + propose plan, then wait` mode.

## Phase 2 — execution rules

Once the plan is approved, or immediately in quick-wins mode:

1. **Specify the evidence before the fix.** Before modifying code, state
   the exact artifact that will prove the change worked. Produce it and
   present it when done.
2. **Eliminate anti-patterns completely.** When adding a lint or static
   check, clean up all existing violations and enforce the rule in CI. Do
   not leave suppressions in place for future agents to copy.
3. **Never add prose when a mechanical check works.** No new agent rule if
   an API or type change, lint rule, or verification script enforces the
   constraint directly.
4. **Cold-start test verification tooling.** Verify any new CLI, script, or
   feature map from scratch, and confirm it hits the exact changed behavior
   rather than something adjacent.
5. **Ship in small, reviewable slices.** Prioritize high-leverage upgrades
   that measurably improve what the next agent inherits.

## Boundaries with neighbor skills

- `agent-knowledge-loops` runs the ongoing loop that turns merged-task
  evidence into checked rules. This skill is the one-shot, whole-SDLC
  audit that decides where constraints should live. Run the audit first;
  the loop keeps it honest afterward.
- `project-quality-gates` sets up the gates themselves. This skill decides
  which gates should exist and which prose rules they should replace.
- `code-cleanup` is behavior-preserving cleanup of existing code. The
  foundational cleanups this audit names are inputs to it, not the audit.

## Pitfalls

- **Adding rules over bad examples.** Agents copy the nearest file more
  reliably than they obey prose. If the example is wrong, fix the example.
- **Prose that restates a checker.** If deleting a rule changes nothing
  because CI already fails on the violation, the sentence is dead weight
  charged on every run.
- **Verification theater.** A harness that exercises adjacent behavior, or
  evidence no reviewer can inspect, is worse than none — it manufactures
  confidence. Cold-start it against the changed behavior.
- **Formal methods as decoration.** Reserve them for the 1–2 state-heavy
  or algorithmic spots where unit tests lie. Everywhere else they are cost
  with no signal.
- **The plan that never lands.** The audit ends in a ranked shortlist and
  an explicit ask. An audit with no chosen slice is just commentary.
