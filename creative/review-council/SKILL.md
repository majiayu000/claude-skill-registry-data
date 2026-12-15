---
name: review-council
description: Runs a blind panel of independent reviewer subagents over a diff/PR/plan, then synthesizes their output through a counselor pass into one consolidated result. Two modes - review (findings on code) and ideate (divergent design proposals). Use for high-stakes reviews, large diffs, pre-plan ideation on epics, or whenever a single reviewer's blind spots matter. Drafts only - nothing is posted without explicit user approval.
---

# Review Council

One reviewer has blind spots. A blind panel - several reviewers who never
see each other's work - surfaces what any single pass misses; a counselor
then merges the noise into signal. Same mechanics serve two modes:

- **review** - independent senior-engineer reviews of a diff/PR/branch.
- **ideate** - divergent design proposals for a plan/approach/epic, then
  synthesis into options with tradeoffs. Pairs with `epic-chunk`: ideate
  the shape first, chunk the winner.

## Step 1 - Frame the question

Write a self-contained brief each panelist receives. It must include:

- The artifact under review: PR number/URL, branch, `git diff <range>`,
  or the plan text itself. Reviewers are BLIND - they get the artifact
  and conventions, never each other's findings.
- The repo's conventions pointer: root `AGENTS.md` plus the relevant
  `.agents/context/` area file(s) for the touched surface.
- ONE assigned lens per panelist (review mode):
  - `correctness` - logic errors, edge cases, off-by-one, error paths.
  - `security-boundary` - input validation at edges, injection, unsafe
    coercion, secret/PII handling.
  - `test-weight` - hollow/tautological tests, missing falsification
    cases, mock echoes, coverage of the actually-wired branch.
  - `architecture` - layer/feature boundaries, dead surface, naming,
    duplication, fit with existing primitives.
- For `ideate` mode, replace the lens with a stance: `minimal-change`,
  `simplest-viable`, `robustness-first`, `reuse-existing` - each
  panelist argues ONE approach, not a menu.

Default panel size is 3; adjust only for genuinely high-stakes work -
each panelist is a full subagent session and costs tokens.

## Step 2 - Run the panel blind

- Spawn one subagent per panelist IN PARALLEL (background), using the
  `reviewer` profile (`.agents/agents/reviewer.md`) when it exists, or
  `subagent_explore` for purely read-only panels. Custom `model:` pins
  in the profile are unpinned by default; pin them only if the user asks
  for a true multi-model council.
- Each prompt is identical except for the assigned lens/stance - same
  brief, different question. Never let panelists see sibling outputs.
- Panelists report findings/proposals with file:line evidence; they do
  not fix code and do not post anything.

## Step 3 - Counselor synthesis

The orchestrator (you) is the counselor:

1. Collect all panel outputs.
2. Dedupe - the same finding reported by two lenses is one finding with
   two sources (note the convergence; it raises confidence).
3. Apply `pr-review-lens` severity calibration (blocker/major/minor/nit)
   for review mode, or merge into a options table with tradeoffs for
   ideate mode.
4. Drop noise: speculative risks that cannot be pinned to a concrete
   trigger, praise, restatements of the diff.
5. Present ONE consolidated result: findings table (review) or options
   comparison + recommendation (ideate).

## Rules

- Drafts only. Nothing the council produces is posted, committed, or
  applied without explicit user approval - same governance as the
  writing skills.
- The council augments `pr-review-lens`, it does not replace it: for a
  normal PR review, run the lens directly; reserve panels for large,
  risky, or contested work.
- Single-agent fallback (no subagent tool): run each lens as a separate
  pass with a fresh context where possible, still blind to prior passes,
  then synthesize. Never let one pass read another's output mid-flight.

## Mirror notice

This file is mirrored byte-identically at
`career-hub/.agents/skills/review-council/SKILL.md` and
`job-tracker-api/.agents/skills/review-council/SKILL.md`. Any edit must
be applied to BOTH copies in the same change.
