---
name: sdd-review
description: Independently review an implementation against its spec, plan and real diff, run the checks, and record a pass, changes-requested or blocked verdict. Use when a plan is in-review, or the user asks to review, QA or approve work built from a plan.
metadata:
  stage: review
---

# Review

Review only in a fresh session opened by the user. If you built this change,
hand back a review prompt and stop. Do not launch a reviewer or fix the code.
For a diff without a plan, use the [diff review guide](references/reviewer.md)
and report findings without changing files.

**Writes:** `review-N-<slug>.md` and the plan's `status`. Nothing else.

## Steps

1. **Read** the spec, the plan, any `design.md`, the report, earlier rounds,
   `AGENTS.md` and `.agents/project.md`.
2. **Get the real diff,** including new files. Record the base commit. The diff is
   the truth and the report is only a guide.
3. **Run the checks yourself.** Do not run anything that writes outside this
   machine.
4. **Judge in this order:**
   1. **Decisions:** nothing contradicts the spec or an accepted decision.
   2. **Acceptance:** each criterion has evidence you saw, not a claim.
   3. **Scope:** nothing outside the plan.
   4. **Correctness:** error paths, edge cases, data handling, concurrency.
   5. **Safety:** open `security` for high-risk work.
   6. **Tests:** they fail when the behavior breaks. Undo a sample of fixes in a
      separate worktree and confirm. Every changed assertion has a reason.
   7. **Structure:** open `quality-review`.
   8. **Convergence:** list each D and AC as met, unmet or unverified.
5. **Write the round** from [assets/review.md](assets/review.md).
6. **Set the verdict** and the plan's status, and report the top findings.

## Verdicts

| Verdict | When | Plan status |
| --- | --- | --- |
| pass | No blocker or major finding, checks pass, every criterion has evidence | `passed` |
| changes-requested | A blocker or major finding | `changes-requested` |
| blocked | Only the user can decide | `blocked` |

- **Blocker:** breaks a decision, security or data. **Major:** wrong behavior,
  missing acceptance or a clear structural regression. **Minor:** does not stop a
  pass.
- An unverified high-risk criterion cannot pass.
- Checks may fail only for reasons proven to exist on the base commit.

## Findings

Each has a file and line, a concrete way it goes wrong, and the required fix. Drop
what you cannot support. Do not reopen spec decisions; raise doubts as `blocked`.

Third failed round on one plan: stop and ask the user.

## Next

Pass: `sdd-ship` when the user asks for the commit. Otherwise send findings back to the builder.
