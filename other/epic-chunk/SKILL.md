---
name: epic-chunk
description: Decomposes a large change into independently verifiable chunks - each with a goal, write scope, file budget, and definition of done - before any code is written. Load at planning start when a change is estimated to touch more than ~15 files, span multiple sessions, or lack a single obvious DoD. For work spanning multiple repos/workspaces, load multi-part-change first; this skill chunks within each part.
---

# Epic Chunking

A change that touches 50+ files cannot be reviewed, verified, or reverted
as one unit - the reviewer drowns and the agent loses the thread. Treat a
large change like an epic: decompose it into chunks small enough that each
one lands, verifies, and rolls back on its own.

This skill is the single-part counterpart of `multi-part-change`: that
skill decides WHO works on WHICH part; this one decides HOW a part's work
is sliced when the slice itself is too big.

## When this applies

- Estimated diff > ~15 files, OR
- Work spans multiple sessions / context compactions, OR
- No single definition of done covers the whole change.

Small, obvious changes proceed normally - this skill adds nothing there.

## Step 1 - Write the chunk briefs BEFORE implementing

For each chunk, write a brief (in the plan, PR description, or task list):

- **Goal** - one sentence: the observable outcome.
- **Write scope** - the directories/files the chunk may touch. Nothing
  outside scope gets edited in that chunk.
- **File budget** - default ≤ 20 files touched. Exceeding it requires a
  written justification in the brief; silently blowing the budget is an
  anti-pattern.
- **DoD** - observable acceptance criteria plus the narrowest
  verification commands that prove them (focused specs, typecheck,
  lint-staged - not necessarily the full gate).
- **Dependencies** - which earlier chunks must land first.

Chunks must be independently verifiable: if chunk N cannot pass its own
DoD without chunk N+1, the boundary is wrong - redraw it.

## Step 2 - Sequence and land

1. Land chunks in dependency order as separate commits (or PRs for large
   epics). One chunk = one commit/PR = one DoD.
2. Each chunk runs its own targeted gates before the next starts.
   Behavior changes still need failing-first tests per repo rules.
3. The final chunk runs the integration gate for the whole epic
   (`npm run verify:push` / `npm run verify:all` in career-hub;
   `uv run python scripts/verify_all.py` in job-tracker-api) plus any
   cross-chunk checks (contract sync, visual baselines, API steps).
4. Chunks that turn out to be wrong get reverted independently - never
   "fix forward" across three chunks at once.

## Step 3 - Guard the blast radius

- Never interleave two chunks' edits in the same working pass.
- If a chunk's diff grows past its file budget mid-flight, STOP: either
  split it or get explicit approval for the larger diff. The
  `check:diff-size`/`check_diff_size` gates exist to catch exactly this -
  do not route around them with a `large-change` marker unless the user
  approved the size.
- If chunks themselves span repos/workspaces, each chunk follows
  `multi-part-change` sequencing (contract first, then consumers).

## Anti-patterns (instant rejection)

- One mega-commit "to save time" that no reviewer can hold in their head.
- Chunks without a written DoD - "make progress on X" is not a DoD.
- Chunks that cannot be verified or reverted independently.
- Exceeding the file budget silently, or marking `large-change` without
  user approval.
- Skipping the per-chunk gates and "verifying at the end" - the end is
  too late to localize a break.

## Mirror notice

This file is mirrored byte-identically at
`career-hub/.agents/skills/epic-chunk/SKILL.md` and
`job-tracker-api/.agents/skills/epic-chunk/SKILL.md`. Any edit must be
applied to BOTH copies in the same change.
