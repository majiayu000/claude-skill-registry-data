---
name: tomidev
description: Tomidev Shell development workflow. On-demand reference for task levels (Direct, Lean brief, Lean plan), feature contract in .agents/designs/features/<feature>/, Engram state tracking, consensus loop, and agent roles.
license: Apache-2.0
metadata:
  author: tomidev
  version: "1.0"
---

# Tomidev Shell Workflow

Personal development harness built around high signal, zero noise, senior-architect rigor, and explicit verification.

## Compose with the project

Project instructions own workflow/lane names, artifact paths and formats, tracking, acceptance and delivery. Use these defaults for undefined aspects and gaps, not as a parallel process. Do not create duplicate artifacts, task lists or Engram indexes. Keep useful builtin mechanisms, and respect explicit incompatible project rules; ask only about unresolved conflicts. No adapter file is needed. Trivial/direct work needs no new plan.

## Task levels (fallback)

When project routing is undefined, pick the level before writing, say which and why in one line, and pick again when something settles. Never decide by the number of files, lines, repositories or tests. The high-risk list is in the orchestrator's Task Size section.

1. **Direct**: understood, not high risk, and someone could finish it from the request and `git diff` alone. Work inline with focused checks. No artifacts or reviewer.
2. **Lean brief**: high risk, but every decision is settled and the request and `git diff` are enough to finish. `request.md` and one independent review.
3. **Lean plan**: after asking, the design still needs the user's approval; or a hard-to-reverse choice has no agreed shape; or the request and `git diff` are not enough to finish. `request.md`, an approved `plan.md`, build by slices and one independent review.

An open decision means asking, and missing understanding means exploring; neither raises the level by itself. Both Lean levels follow `tlc-spec-lean`: one review per feature, one fix pass, and no second review unless the user asks.

## Feature Contract & Engram

Reuse the project's tracking authority and identifiers. Only when it is undefined, Lean work keeps `request.md`, `plan.md` (Lean plan) and `review.md` in `.agents/designs/features/<feature>/`. Large work also keeps `feature.md` there and an Engram copy under `features/<feature>/state`.

## Consensus Loop

Use it only in Lean plan, when the plan is difficult or ambiguous, whatever its size. A clear plan gets no judges. Judges review the same project plan before execution and before the user approves it, even when the project does not define plan judges. Respect explicit incompatible project review procedures. Trivial/direct work needs no new plan.
1. **Blind critique**: dispatch `jd-judge-a` and `jd-judge-b` concurrently against that plan.
2. **Adjudication**: the orchestrator answers every finding: `accept` (adjust the plan) or `reject + evidence`.
3. **Consensus or escalation**: stop as soon as neither judge has an open severe finding, up to 3 rounds. Without consensus after round 3, stop and ask the user with the debate summary.

## Builtin Agents Roster

- **Primary Orchestrator**: Plans, adjudicates consensus, coordinates delegation, and answers user questions.
- **gentle-ai-explore**: Read-only repo scout for gathering context within tight budgets.
- **gentle-ai-worker**: Scoped writer restricted to allowed surfaces and `.agents/designs/features/`. Uses test-first on the project's acceptance criteria (`request.md` or `plan.md` in the fallback). Never commits or pushes.
- **gentle-ai-verify**: Read-only independent reviewer. Runs the one review at Lean closure against project criteria (`request.md` and `plan.md` in the fallback).
- **jd-judge-a & jd-judge-b**: Independent blind judges for difficult or ambiguous plans. `jd-judge-a` also runs the Lean plan's break round when the plan writes to a third party or has a one-way door; the judges' review counts as that round when they are owed.
- **code-reviewer**: Read-only code reviewer for `requesting-code-review` covering Risk, Resilience, Reliability, and Readability/Simplification (single run on bounded diffs, or parallel instances scoped by focus axis on complex changes). The report always says whether code review ran.
- **review-refuter**: Independent read-only refuter. Judges the Critical and Important findings of a code review (corroborated, refuted, inconclusive) before the orchestrator corrects anything.

## Strict Safety Constraints

- **Never commit or push automatically**: Commit or push only when the user asked for it in the current turn. The shell also asks the human to confirm each commit or push in a dialog, in every mode; headless and child sessions cannot approve one. A blocked commit or push means asking the human, never retrying around the block.
- **Never push to upstream**: Keep personal work contained.
- **No speculative scaffolding**: Write only code needed to satisfy the verified obligations.
