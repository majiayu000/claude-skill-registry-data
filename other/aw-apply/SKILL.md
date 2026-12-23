---
name: aw-apply
user-invocable: false
version: 5.0.3
description: >
  Local minimal-mode apply for agentic-workflow itself (repo-internal,
  never distributed): routes the request to the cheapest path the workflow
  owns — the one-shot verdict when its six conditions hold — and otherwise
  applies inline without dogfooding: verbatim specs, audit-compatible
  planning ledgers, fixtures first, the owner is the external verifier.
  Triggers: "aw-apply", "apply this locally", "fix the findings",
  "continue the unit", "local apply".
metadata:
  internal: true
---

# aw-apply — the local minimal mode, applied

**Repo-internal** (`metadata.internal: true`): invoked by reference in this repository's sessions (read this file and follow it); this skill drives work on
agentic-workflow itself and is never offered to a target project; a portable,
ceremony-free projection of the same contract ships as the pi package's
`/aw-apply` prompt for repositories without this workflow.

**Runner commands** below are `runner <subcommand> [args…]` — the launcher,
its order and the pin are owned by
[references/RUNNER.md](../runner-contract/references/RUNNER.md). Read its
§The two-step resolution once per session and run every command at the
answered form; re-resolve when the pin, the shell or the override changes.

## Turn contract

Load and verify the **canonical**
[Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md)
(11 boxes) before ending every turn. Skill-specific additions:

```
✓ The routing decision is recorded before any target-surface byte changes —
  one of `one-shot` | `local-minimal` | `unit-lane` | `ask`, each with the
  evidence that produced it (the tier verdict, the conditions checked)
✓ Live-tree guard: code this change introduces (commands, hooks, emitters,
  scripts with side effects) never runs against the live repository or a
  shared worktree before verification — mutating paths run only in
  `mktemp -d` scratch; an accidental side effect is disclosed, cleaned and
  reported in the handoff, never hidden, never doubled
✓ No self-approval: the turn ends with the diff summary, the ledger state
  and every failed/skipped/pending check named honestly — the owner is the
  external verifier; a checkbox or a passing suite grants nothing
✓ State moved only through the writers that own it: `ceremony roadmap
  row-upsert` / `row-remove` with the CAS expectation (`--expect <sha>`) and
  the key-cell rule (`row-upsert` accepts the composed `done · [#N](url)`
  settle cell the checker demands; `row-remove` removes the row(s) keyed to
  the unit); the journal through `runner journal write` (corrections via
  `--supersedes`); `runner unit-doc validate` after every consumed-ledger
  write — never a hand edit, never a hand deletion
✓ When routing chose `one-shot`: the record is exactly
  [references/ISSUE_PROCESS.md](../triage-issue/references/ISSUE_PROCESS.md)'s
  one-shot record (pre-spec cut, owner consent, `runner gate-receipt run`,
  the issue's dated closing comment with the digest, `ceremony passive add`
  when the classifier answered `passive`) — no unit ledgers, no EXTERNAL
  VERIFY receipt run for it
```

## When to use

- The owner asks for work on agentic-workflow itself without the full lane:
  a one-file fix, a wording repair, a docs correction, an evidenced small
  change, a correction batch on a reviewed diff.
- A routed hand-off: `/aw-review` naming the smallest action for a
  finding it may not fix itself.
- The request names a verb — `continue` (next incomplete phase of a unit
  doc), `fix findings / repair` (one correction batch on the latest
  `EXTERNAL VERIFY` blockers), `re-verify` (hand back to `/aw-review`).

## Step 0 — Discover the project (always first)

Before any byte changes, read the state that answers the request:

1. `runner workflow-status` — the sensor's envelope: what is in flight and
   what it recommends.
2. `docs/ROADMAP.md` — both tables (`## Features`, `## Fixes`): the row for
   the issue in play, its status and its linked PR.
3. The unit dir `docs/fix/<issue>-<topic>/` (or `docs/features/…`) when one
   exists — its SPEC, its ledgers, its latest `EXTERNAL VERIFY` receipt.
4. `.agentic-workflow/journal/` tail and `docs/LOGS.md` — what the previous
   sessions did and left pending.

Print what you found before acting; the state decides the sequence, the
words only pick the verb. Then route.

## Routing — the route this request deserves

The machine oracle first, computed never chosen:

```text
runner ceremony tier classify --paths <the planned set>
```

Its verdict (`risk-tier-verdict@1`) is not overridable by this prompt. Then
the workflow's own cheapest route, in order:

1. **`one-shot`** — the verdict
   [references/ISSUE_PROCESS.md](../triage-issue/references/ISSUE_PROCESS.md)
   owns (§The triage verdicts). Read its one-shot block and evaluate its six
   conditions against evidence — every condition must hold; one you cannot
   evidence disqualifies the verdict, and a `standard` or `high` tier answer
   disqualifies it outright (fail closed upward). When it holds and the
   owner consents, execute the one-shot flow the same file defines and end
   there — this skill's ledgers and review machinery do not run for it.
2. **`local-minimal`** — one-shot disqualified (typically: the surface is
   consumed elsewhere, or the tier answered `standard`), but the change is
   still small and the owner ordered inline work. Continue with §Process,
   and the diff is handed to the owner as the external verifier.
3. **`unit-lane`** — a design decision is pending, the change is
   cross-cutting (a command family, a schema field, a package surface), or
   the owner asks for the lane. Stop and recommend `/unit-lane`: the lane
   owns triage, phase batching and Relay orchestration — this skill never
   creates a relay.
4. **`ask`** — the state contradicts the intent or two continuations are
   possible: one focused question, then stop.

The §0 outcome contract never changes: `proceed`, `empty` (nothing matches —
record the search receipt, that counts as done), `ambiguous`, `mismatch`.

## Process — the local-minimal arm

1. **Verbatim intent.** Number the request `S1..Sn`, quoting the owner's
   words exactly — error messages, examples, boundaries. Every later
   decision cites its `S#`. Never summarize, never add a requirement nobody
   asked for; an assumption is marked as an assumption.
2. **Frozen-failure corpus first.** If the change repairs known failures,
   each one's reproducer becomes a failing check before anything is
   implemented — the change is done when every reproducer passes. Nothing
   else is padded in; a change that repairs no known failure says so.
3. **Fixtures before the real tree.** A new mechanic (grammar, lint, script,
   template) is validated on a throwaway copy — a `mktemp -d` toy repo or
   fixture unit docs — removed afterwards. Only then do the real files
   change.
4. **Work inline — never this repo's own review machinery on its own
   surgery.** No `review-change`, no `audit-pr`, no fold cycle, no
   self-granted gate exception. The deterministic gates (tests, lints) run
   always.
5. **Freeze the planning ledgers before the first line of code** — row
   contracts owned by
   [references/LEDGERS.md](../pre-execution-review/references/LEDGERS.md),
   mirrored in the fix template: `### Planning evidence` (`PE-001, …`),
   `### Obligations` (the 9-column shape, every validator a backticked
   command plus its required outcome, every row `planned` at cut), the
   `## Acceptance criteria` section frozen one observable criterion per
   `S#`, and the **computed risk tier** pasted into `## Risk tier` (§
   Routing's verdict — computed, never chosen). XS/S embeds the ledgers in
   the unit doc; M/L freezes them beside it — never both. An empty ledger
   is a defect: one `n/a: <reason>` row at minimum.
6. **Implement test-first, differential, in slices.** One RED test per
   requested rule, observed failing; for every existing command sharing
   changed code, one test proving the previous behaviour holds. Run each
   touched command against a copy of the base commit and against the
   change — a stdout/stderr/exit difference nobody asked for is a
   regression: fix and pin it. Model memory is never a source: a claim of
   the shape "tool v behaves like X" is `inferred` until checked against
   the version the project pins, and the source lands in the affected PE
   row. Conventional Commits, tests and docs beside behaviour.
7. **Documentation and state ship in the same change**, through the
   writers — the Turn contract's state-write box is the rule.
8. **Verify like a writer, hand off like one.** Every obligation row flips
   to `verified` only on a foreground-run validator whose evidence lands
   where the row's `required-evidence` cell names — or an evidenced
   `n/a`. Then run the declared verification commands in the foreground
   and report each as `command: observed result`. Then stop and present
   the diff summary, the ledger state, the verification block, the
   documentation state and every failed/skipped/pending check — the owner
   is the external verifier.

## Guardrails

Allowed: the deterministic gates; the writers; scratch copies; one focused
question when the state is ambiguous; reading any skill reference this
routing cites.

Forbidden: running `review-change`, `audit-pr` or a fold cycle on this
change; creating or dispatching a Relay (the lane owns that); hand-editing
a roadmap row, a projection, or a written journal entry; weakening,
deleting or skipping a failing assertion (IR3 — the code the test judges is
what changes); deferring out of the unit (a SPEC amendment is the deferral's
only door); padding the request with requirements nobody asked for.

## Relationship to other skills

- [`triage-issue`](../triage-issue/SKILL.md) — owns the `one-shot` verdict
  and its six conditions; this skill quotes it, never restates it.
- [`unit-lane`](../unit-lane/SKILL.md) — the destination the routing
  recommends for design-heavy or cross-cutting work; the lane composes
  Relay legs and phase batching from the project's own config.
- [`aw-review`](../aw-review/SKILL.md) — the external verifier
  this skill hands its diff to; its receipts are the correction batches'
  input.
- [`workflow-status`](../workflow-status/SKILL.md) — the state sensor this
  skill's Step 0 reads.

## Done when

- The routing outcome is named with its evidence, and the route it chose was
  followed — `one-shot` ended at its own record, `local-minimal` ended at
  the hand-off, `unit-lane` ended at the recommendation, `ask` ended at the
  question.
- Nothing in the tree moved outside the writers, and every gate the change
  can run ran green — or its red is named honestly in the handoff.
- The turn ends with the diff visible and the owner holding the verdict —
  nothing was self-approved.

→ Next: /aw-review <unit dir> — the external verdict on the diff this route applied
  · /unit-lane <NN-slug or idea> → routing answered design-pending or cross-cutting
  · the owner's verdict → the correction bounds (§Process 8) start from it
