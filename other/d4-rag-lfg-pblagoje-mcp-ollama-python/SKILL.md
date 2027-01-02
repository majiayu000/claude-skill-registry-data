---
name: d4-rag-lfg
description: "End-to-end pipeline: d4-rag-plan → blocking user gate → d4-rag-work → d4-rag-review. Use when the user wants plan, build, and review in one pass."
---

# d4-rag-lfg — plan → gate → work → review

Thin orchestrator. Run each lane by reading and following that skill’s
`SKILL.md`; never inline a summary of what the skill would have done.

```
/d4-rag-lfg <task description>
/d4-rag-lfg docs/plans/<existing-plan>.md    # skip plan lane; start at gate
```

## Lane 1 — Plan

If the task is plainly tiny (1–2 files, no architecture), say so and offer
`d4-rag-work` direct mode instead. Honor the user’s choice.

Otherwise invoke `d4-rag-plan` (it owns the depth question). Record the plan
path under `docs/plans/`. If the input is already a plan path, skip to Lane 2.

## Lane 2 — Gate (blocking)

Present objective, proposed changes, sequence, top risks, open questions, and
plan path. Ask:

1. **Proceed to work**  
2. **Stop here** (plan is the deliverable)

Do not proceed without an explicit choice. On deepen request, run `d4-rag-plan`
Deepen on the plan file and return to this gate.

**Headless / non-interactive:** stop after Lane 1 (option 2); never auto-execute.

## Lane 3 — Work

Invoke `d4-rag-work` with the plan path. If it reports structural drift needing
re-plan, Deepen and return to Lane 2.

## Lane 4 — Review

Invoke `d4-rag-review` on the resulting PR/branch/local surface. Surface the
verdict. Small fixes → `d4-rag-work` direct mode; larger → plan gate. Re-review
once after fixes; then stop looping and report remaining findings.
