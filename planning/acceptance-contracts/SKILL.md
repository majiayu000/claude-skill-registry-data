---
name: acceptance-contracts
description: Use when a feature needs a test-first acceptance contract whose green criteria may change only through an explicit recorded entry, so agents implement against agreed criteria instead of silently weakening them.
license: MIT
---

# Acceptance Contracts

## Purpose

Give every feature an explicit, test-first acceptance list: what must be
true, at which seam it is proved, and who owns it. Once a criterion is green,
it changes only through a visible contract-change entry — never silently.
The contract is the boundary between "the work is done" and "the agent says
the work is done", and it is the machine-checkable form of the spec's agreed
test seams.

This skill extends the `planning-spec` seam discipline: the spec agrees the
seams; the contract records them per criterion with status and change
history. It is the project-side mirror of this pack's own rule that a
validator or fixture may never be weakened without a visible, deliberate
change record.

## Activate when

- a discussed feature is being written up (`planning-spec`) or sliced into
  tickets (`planning-tickets`) and its acceptance must be pinned
- implementation is about to start and "done" needs an agreed, checkable
  definition
- an agent session is about to modify an existing acceptance criterion or
  the test that proves it
- a review must verify that a change respected the feature's contract
- a green acceptance broke and the break must be resolved honestly
  (fix the code, or record the contract change — never the quiet third path)

## Repository inspection

- read the feature's spec or tracker item for the agreed test seams and
  decisions (`docs/planning/`, the planning tracker's items)
- find where acceptance contracts live: `docs/acceptance/` is the default
  home; use the existing directory if the project already has one
- read prior acceptance contracts for this project's house shape and index
  format; follow them instead of inventing a second layout
- locate the existing tests covering the touched behavior and the prior art
  the spec named for each seam
- check how CI runs tests (which commands, which paths) so every criterion's
  seam actually executes in the project's gate

## Decision rules

1. **Test-first, not code-first.** The contract is written when the spec is
   written, from the agreed seams — before implementation. Criteria derived
   after implementation by reading what the code happens to do are not
   acceptance; they are a transcript.
2. **Every criterion has an id, a statement, a seam, an owner, and a
   status.** The status is `red` until its seam proves it, then `green`.
   "Owner" is the owning skill or the person accountable for that boundary.
3. **Green criteria change only through the change log.** Removing, relaxing,
   re-scoping, or broadening a green criterion requires an entry in the
   contract's change log stating what changed, why, and who decided. A
   change with no entry is a weakening, whatever its intent.
4. **Weakening is defined, not felt.** A criterion is weakened when it
   proves less than before: a seam replaced by a lower or narrower one, a
   boundary case dropped, an exact value loosened, a fixed quantity turned
   into "reasonable". Adding criteria or tightening them is not weakening
   and needs no entry beyond a change-log note.
5. **Extend, do not edit, the tests that prove a green criterion.** Adding
   assertions is normal; deleting, editing, or reordering the lines that
   made the criterion green requires a change-log entry in the same commit.
   This is the project-side form of this pack's fixture-integrity rule.
6. **The contract is the index; the tests are the proof.** The contract
   states where each criterion is proved, it does not restate test bodies.
   Contract and tests stay in sync: a criterion whose seam file is gone or
   renamed must be re-pointed in a change-log entry.
7. **One contract per feature, bounded.** If a contract needs more than a
   page, the feature is too big; hand it back to `planning-tickets` for
   slicing.

## Contract template

```markdown
# acceptance/<feature-id> — <title>

| id | criterion | seam | owner | status |
|---|---|---|---|---|
| AC1 | refund cannot exceed invoice total | POST /refunds request test | rails-authorization | red |
| AC2 | partial refund preserves line tax | Refund#issue! model test | rails-active-record | red |

## Change log
- 2026-12-12 created from spec docs/planning/0042 (planning-spec).
```

A criterion becomes green by running its seam and updating the status in
the same commit that lands the passing test. A change-log entry uses:

```markdown
- 2026-12-14 AC1 seam moved POST /refunds → RefundsJob test; same
  boundary, system seams too slow for CI (decided: <who>, spec 0042).
```

## Agent review checklist

- [ ] criteria written before implementation, from the spec's agreed seams
- [ ] every criterion has id, criterion, seam, owner, status
- [ ] green statuses flip in the same commit that lands the passing tests
- [ ] every difference from the creation entry has a change-log entry with what, why, who
- [ ] tests proving green criteria were extended, never edited or deleted
- [ ] one bounded contract per feature

## Anti-patterns / failure modes

- writing criteria after the code exists, phrased to match what the code
  already does
- silently deleting or editing a green criterion's test to make a failing
  suite pass
- moving a criterion's seam downward (system → request → model) without a
  change-log entry saying why
- dropping the edge case that made the criterion precise
- letting the contract and the tests disagree about what is proved
- a contract so long nobody reads it, or so vague ("behaves reasonably")
  nothing is proved
- storing contract history in chat instead of the change log

## Verification

- every criterion's seam file exists, is registered in the project's test
  run, and currently passes for green criteria
- the change log accounts for every difference between the current contract
  and its creation entry
- `git log --follow docs/acceptance/<feature-id>.md` shows contract changes
  as deliberate commits, not drive-by edits

```bash
<pack test command> <seam files for this contract>   # proves the green rows
# agentic-rails-pack#commands.test, resolved from
# stack-pack/agentic-rails-pack/profile.json
```

## Source foundation

Built for this pack's RFC 0001 (`docs/rfc/0001-agentic-rails-pack.md`)
from the Rails AI initiative's observed Stage-3 failure modes (agents
breaking existing acceptance contracts; https://rubyonrails.org/ai) and
this pack's own machine-check of the same rule
(`test/fixture_verifier_weakening_test.rb`: a verifier or fixture is never
weakened without a visible change). Test-first criteria extend the
`planning-spec` agreed-seams discipline.
