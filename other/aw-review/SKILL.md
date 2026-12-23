---
name: aw-review
user-invocable: false
version: 5.0.3
description: >
  External verification pass for an agentic-workflow change someone else
  implemented (repo-internal, never distributed): a read-only verdict bound
  to the base commit — blockers versus the baseline, the already-recorded
  filter, the ceremony scope, a sibling sweep, a spot check and a SHA-bound
  receipt. Triggers: "aw-review", "verify this change", "external
  verify", "is this ready", "delta verify".
metadata:
  internal: true
---

# aw-review — the external verdict

**Repo-internal** (`metadata.internal: true`): invoked by reference in this repository's sessions (read this file and follow it); this skill verifies work on
agentic-workflow itself and is never offered to a target project; a portable,
ceremony-free projection of the same contract ships as the pi package's
`/aw-review` prompt for repositories without this workflow.

**Runner commands** below are `runner <subcommand> [args…]` — the launcher,
its order and the pin are owned by
[references/RUNNER.md](../runner-contract/references/RUNNER.md). Read its
§The two-step resolution once per session and run every command at the
answered form; re-resolve when the pin, the shell or the override changes.

## Turn contract

Load and verify the **canonical**
[Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md) —
this skill declares the **read-only profile** (boxes 1–5 substituted by the
canonical read-only box). Skill-specific additions:

```
✓ Strictly read-only by mechanics: no `git commit`, no `git push`, no
  branch creation, no `gh pr create/edit/comment` — the one sanctioned
  write is this verdict's receipt, appended append-only and dated to the
  unit dir's evidence carrier; findings that need code route back to
  /aw-apply (the implementer owns every correction), never fixed here
✓ Unproven mutation paths are never executed against the live tree or a
  shared worktree — commands the change under review introduces or modifies
  that can write or mutate run only in `mktemp -d` scratch, network cut;
  executing one against the live tree is a blocker on the verification
  itself: disclose, clean, name it in the verdict
✓ Anti-self-verify: this conversation contains no `/aw-apply`
  execution for this unit — you did not apply what you are verifying; the
  cross-check reads the unit's journal fragments and `## Log` session ids
  and this session wrote none of them. Either failing → answer `mismatch`
  and stop: a fresh session or the owner is the external verifier
✓ The three noise rules applied and visible in the receipt: an
  already-recorded defect is counted once on the `Known:` line (never
  re-reported), the verdict judges the mode's own contract (never what only
  the lane produces or what only the owner decides), and a recorded claim
  is validated by the claim it carries, never recomputed
```

## Step 0 — Bind the state, resolve the target

Do not start from free text. First argument, when given, is the target — a
unit dir or PR: `${1:-not given; state binds}`. Bind, in order: the unit dir
the change belongs to (the branch's unit doc and its ledgers), the base ref
(default `origin/main`), and the **latest `EXTERNAL VERIFY` block or review
verdict already recorded** for that unit.

- Corrections have landed since the last receipt → **delta verdict**:
  re-verify those blockers and the delta diff only, then the spot check. No
  corrections since → full verdict, once.
- Free-text intent (`${2:-the work on this branch}`) is an owner **override**
  of the target — it selects *what* is verified, never waives any check
  below.
- State cannot bind (several candidate units, no ledger, contradictory
  heads) → that is a `mismatch`: report state + evidence, ask the owner one
  question, stop.

## Verdict per claim

For every claim the change makes (its `S#` / stated intent), check the bytes
and the behavior:

- Run the declared verification commands yourself and record
  `command: observed result`.
- **Blocker** = a change-caused defect that reproduces with realistic input
  and **did not** reproduce at the base commit — prove the base side with a
  copy in `mktemp -d` scratch when needed (committed never, removed after).
  Apply the **stability check** before calling it a blocker: the reproducer
  must stay quiet on unrelated changes — one that also fires on untouched
  adjacent code is misattributed; report it as an advisory instead.
- Defects already present at base, and out-of-domain inputs, are
  **advisories** — report them, never as blockers, and only a **new**
  finding is recounted under `Advisories:`.
- **Already-recorded defect filter.** Before a defect becomes a blocker or
  an advisory, read what the record already owns about it: the unit's prior
  receipts and their advisories, the unit doc's `## Findings` / `## Log`,
  sibling units' receipts the diff touches, the `docs/ROADMAP.md` Fixes
  rows, `known-issues.md`, `scripts/test-timeout-allowlist.json`, and the
  forge issues those records name. A defect any of them already records is
  counted **once** on the receipt's `Known:` line with its pointer and
  blocks nothing. It becomes a blocker only when **this change worsened
  it** — the base-vs-head delta proves the new aggravation, and then only
  the delta is the blocker, never the standing defect.
- **Ceremony scope (what the verdict may demand).** This mode never runs
  the lane, so the verdict judges **the mode's own contract** — the
  verbatim `S#`s, the frozen ledgers read by the machine reader
  (`runner unit-doc validate`), their validators re-run green here, the
  declared verification commands, the base-vs-head diff, the sibling sweep,
  the spot check — plus the delivery surfaces the apply shape promises
  (docs and state written through the writers that own them). It never
  demands what only the lane produces or what only the owner decides: the
  review pack and its adversarial runs, phase-lint over unit docs this
  change does not touch, the roadmap row's lifecycle (the removal writer is
  `ceremony roadmap row-remove` since issue #926; the status legend's
  vocabulary is issue #921's), the changeset
  train's state, or any ceremony-profile piece a tier would imply in the
  lane. A gap in those is the owner's queue, not this verdict's finding —
  at most one dated line in the receipt's prose naming the owning surface,
  only when it will bite the next run. A sibling page that is merely
  **silent** about the change's behaviour is not a finding: only a page
  asserting the old truth is.
- **Recorded claims are validated by the claim, never recomputed.** When
  the change's prose records a count, an enumeration or a measured number,
  verify the **claim it carries** (the property it asserts) by reproducing
  the property. Never recompute the literal with a different denominator
  and report the drift as a defect — a count measured over a different
  input set is a note on the receipt when the property reproduces, not a
  finding.
- Silently ignoring an explicit option with success, or changing existing
  output nobody asked to change, is always a blocker.
- The change's own new tests are never evidence of correctness — a writer's
  test can lock a bug in. For each `S#` whose verbatim wording carries an
  example, an error message, or a boundary, derive at least one probe of
  your own from that wording and run it; re-running only the tests the
  change ships verifies the writer, not the request.
- **Contract-text qualifier check** — when the diff touches contract or
  instruction text (SKILL.md, skill references, guides, normative blocks,
  templates): for every sentence the change removed or rewrote, compare it
  against the base and report (a) each lost qualifier — a scope, condition,
  exception, or quantifier such as "only", "every", "never", "unless" —
  that does not survive in the new text, and (b) each rule the rewrite
  turned from conditional to absolute, or the reverse. A lost qualifier or
  flipped modality on a binding rule is a blocker; on prose, an advisory.
- **Completeness closure**: every `S#` resolves to a task carrying its
  `(Implements: S#)` with a validator that re-runs green here, or to a
  recorded dated disposition. An `S#` with neither is a blocker — the need
  it names was silently dropped.
- **Obligations closure**: every row of the unit's `### Obligations` ledger
  is `verified` with a validator that re-runs green here, or an evidenced
  `n/a` — any `planned`/`in-progress`/blank/`deferred` row, or a `verified`
  whose stated outcome no longer reproduces, is a blocker naming the ids.

## Sibling sweep (the surviving-mentions check)

Grep for every mention of what the change removed or rewrote — comments,
prose, declared validators, manifest narrations, sibling sections. A
surviving mention asserting the old truth is a blocker: the fix landed in
one surface and its siblings kept lying.

## Spot check

Re-run **one** reported verification command end-to-end and compare against
the reported output. If they disagree, everything reported is untrusted —
say so.

## Honest close — return exactly this, and persist it

```text
EXTERNAL VERIFY — base: <sha> · head: <sha>
Blockers: <n> — each: file:line, reproducer, base-vs-head evidence
Advisories: <n> — each: file:line, why advisory (new findings only)
Known: <n> — each: file:line → the pointer that already owns it
Sibling sweep: <clean | list>
Completeness: <S#s resolved | open ids>
Spot check: <command> → <match | mismatch>
Verdict: VERIFIED | NEEDS-DECISION (<open blockers>)
```

Then append this block, verbatim and dated, to the unit dir's evidence
carrier (the unit doc's evidence section, or an `external-verify.md` beside
it) — the receipt is what makes the next run a delta verdict and keeps the
verdict auditable. No fix suggestions beyond naming the blocker and the
smallest action: corrections belong to `/aw-apply` under its own
correction bounds (one batch → one blockers-only recheck → a second pass
only if the same blocker persists → one decision request naming the open
blockers; a new finding never earns another cycle).

## Guardrails

Allowed: reading anything; running the declared validators and any
deterministic read-only command; scratch copies in `mktemp -d`; the one
receipt write; one focused question when the state cannot bind.

Forbidden: committing, pushing, branching, forge mutation, or editing any
file other than the receipt; running the review pack's passes or an
adversarial fleet (the lane owns those); executing an unproven mutation
path against the live tree; re-reporting a defect the record already owns;
recomputing a recorded number with a different denominator.

## Relationship to other skills

- [`aw-apply`](../aw-apply/SKILL.md) — the only correction
  route for this verdict's findings; its correction bounds own the loop.
- [`audit-pr`](../audit-pr/SKILL.md) — the lane's own merge gate for units
  that ran the lane; a minimal-mode unit is verified here, not there.
- [`fold-findings`](../fold-findings/SKILL.md) — not invoked by this skill:
  persisted fix-now findings ride `triage-issue`'s routing, and this
  verdict's blockers are unapplied corrections, not a findings ledger.

## Done when

- The verdict block is returned exactly as shaped, every number in it is
  backed by a run recorded in the transcript, and the receipt is persisted
  beside the unit's evidence (the one write).
- Every blocker names its base-vs-head proof and the smallest action; every
  `Known:` row names the pointer that already owns it.
- The turn ended read-only except the receipt, and the owner holds the
  decision — merge, corrections, or the next probe.

→ Next: /aw-apply <unit dir> — one correction batch on this verdict's blockers, if any
  · the owner's merge → the verdict was VERIFIED and the PR is theirs to land
  · a fresh /aw-review session → when the corrections change the diff and a delta verdict is owed
