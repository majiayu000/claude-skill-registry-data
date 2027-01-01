---
name: no-prose
description: Audit the docs, rules and skills agents read across a repo, turn enforceable rules into checks, and on request test whether the rest helps.
disable-model-invocation: true
---

# No prose

Scope: the directories and files the caller names, else the repository root.

## Inventory

List every unstructured agent-facing file in scope: `CLAUDE.md`, `AGENTS.md`, `.claude/rules/**`, `.claude/skills/**`, `.claude/agents/**`, and architecture or spec docs. For a multi-file audit, record each file's byte size and the total.

## Enforce

Encode before you ablate. Apply "Prose agents read" in `../technical-writing/SKILL.md` to every claim in every file in scope, not just to each file.

- No prose survives, or a single short file keeps only concise guardrails no check can encode → stop and reply in a few lines, with no ablation and no byte counts.
- The caller did not ask for Ablate → stop, and close with one line saying Ablate can test the surviving prose, not a plan for it.

## Ablate

Only when the caller asks. Before the first run, state how many runs it takes and an estimate of their cost. Run it per the [Eval playbook](../empstack/playbooks/eval.md), which covers pre-registering the prune rule, blinding, grading, and the transcript and leak audit. What no-prose adds:

1. One representative real task from the repository, with an objective rubric and automated probe tests.
2. Start with 2 runs each of A, the full current instructions and skills, and C, minimal root instructions with no skills and no extra docs.
3. Add B, domain-only instructions, and more runs only when the result sits near the pre-registered threshold.
4. Run every arm on a clean commit that differs from the others only in the text under test.
5. In each transcript, count the files the run opened, not the files that only sat in its system prompt.

## Prune

1. Report the scorecard across the arms you ran: medians, run spreads, probe pass rates, and byte sizes before and after.
2. List every doc and skill no run opened, every leak or blinding defect, and every case where extra text helped or hurt.
3. Delete every doc, rule or skill that fails the pre-registered prune rule, however good the case for keeping it sounds.
4. Turn each failure mode that recurs across runs into a test, type or lint, not new prose.
