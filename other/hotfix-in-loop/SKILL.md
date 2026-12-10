---
name: hotfix-in-loop
description: Use when a GitHub issue is clear but too large for one safe hotfix. Freezes the issue's acceptance criteria, splits them into small vertical-slice chunks, runs the full hotfix flow per chunk (plan, independent review, implement, verify, commit "Refs #N"), tracks evidence in a ledger, and allows "Closes #N" only after every criterion is re-verified and independently audited. Trigger on "hotfix-in-loop", "hotfix in loop", "chunked hotfix", "split this issue into hotfixes", "too big for one hotfix", or "hotfix this issue chunk by chunk".
---

# Hotfix In Loop

Provides a disciplined loop for an issue too large for one safe hotfix: deliver it
as a sequence of hotfixes until every acceptance criterion (AC) is met and the work
can honestly claim `Closes #N`.

This skill orchestrates; each chunk runs the `hotfix` skill. It adds what `hotfix`
lacks: AC intake, chunking, per-chunk verify + commit, ledger, sync, pacing, and
the closing gate.

## When to Use

| Situation | Route |
|---|---|
| Whole issue fits one brief plan (≤5 bullets, ~1–4 files) | `hotfix` alone |
| Issue is clear but needs ~2–8 hotfix-sized chunks | **this skill** |
| New architecture, contested requirements, or >8 chunks | `pocket-grinding` |

## Local-First

The loop runs fully without `gh`: paste the issue, keep sync off, and hand the PR
body to the user. Every GitHub read or write is an optional agent step the user
consents to; the Pocket CLI never calls `gh`.

## Pocket Education Guard (once per loop)

Run the `hotfix` Education Guard **once** at setup. Record the answer in the ledger.
It carries over to every chunk; do not re-ask per chunk. If the learner implements,
hand off to `pocket-education` and stop this loop.

## Phase 0: Setup (once)

1. **Fetch the issue.** `gh issue view <N> --comments`. No `gh` or no access → ask
   the user to paste the issue text.
2. **Intake and freeze ACs.** Load `references/ac-intake.md`. Extract explicit ACs, or
   normalize implicit ones into testable statements (grinding-lite). Every AC starts
   `FAILING`. Show the list; after the user confirms, the list is **frozen**.
3. **Chunk.** Same reference. Vertical slices, dependency-ordered, each covering ≥1 AC
   and independently verifiable. Every AC maps to ≥1 chunk (coverage matrix).
4. **Create the ledger.** Load `references/ledger-format.md` for its location and
   template (under `docs/pocket/hotfix-loop/`). Record baseline SHA and working
   branch (create one if on the default branch).
5. **Ask once about issue sync** (default `off`). "May I post one progress comment
   on #N and edit it in place after each chunk?" Record `sync: on|off`. Never post
   without this consent.

## Phase 1: The Loop (one chunk at a time)

For the next `TODO` chunk, in order:

1. **Mark it `IN_PROGRESS`** in the ledger.
2. **Run `hotfix` for this chunk** (invoke the skill; pass the chunk scope and its ACs).
   Its 5 steps apply in full: brief plan → **independent subagent review** → fix
   CRITICAL → implement. Overrides inside the loop:
   - Plan needs >5 bullets → do **not** escalate to `pocket-grinding`. Stop, split
     the chunk in the ledger (`SPLIT` → new chunks), and continue with the first one.
   - Escalate out of the loop only for architectural or contested requirements.
   - Implementation reveals work outside the chunk → record it as a **new chunk**
     in the ledger; never absorb it into the current one.
   - Before implementing, log the reviewed plan verbatim and the review verdict in
     the ledger. Resume compares against this record.
3. **Verify the chunk** with real commands: its own check, plus the full statement
   of every AC it completes. Paste output, not a summary. Run the project's full
   test suite too. A failure means the chunk is not done.
4. **Commit once** for the chunk: `<type>(<scope>): <summary> (refs #N)`. **Never** a
   closing keyword in any chunk commit — not even the last one. Closing keywords:
   close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved.
5. **Update the ledger**: chunk `DONE` + SHA. An AC turns `PASS` (with command,
   output excerpt, SHA) only when its complete frozen statement is verified. ACs a
   chunk only advances or unblocks stay `FAILING`.
6. **Sync** (if `sync: on`): edit the one progress comment in place.
7. **Checkpoint.** Report chunk result + AC coverage, then **stop and wait** for the
   user unless a batch run is authorized (see Pacing):

   ```
   Chunk C2 DONE — 3f9a1c2 "feat(export): apply active filters (refs #142)"
   Review: APPROVED round 1 (1 WARNING fixed)
   Verify: npm test -- export → 14 passed; manual filter check OK
   ACs: 3/5 PASS (AC1, AC2, AC5) · FAILING: AC3, AC4
   New chunks: none · Next: C3 "ISO-8601 dates" (AC3)
   Continue with C3?
   ```

**Review rounds.** One round = one reviewer dispatch. If round 3 still returns any
CRITICAL — same finding or a new angle — the chunk is `BLOCKED`. Think a CRITICAL is
wrong? Never downgrade it yourself. Record your counter-argument in the ledger and
ask the user. Only the user may authorize one fresh reviewer as tie-break.

**Code written before its plan** is an unreviewed draft, not chunk progress. Write
the plan for the chunk's scope (not reverse-engineered from the code), dispatch the
review with the draft diff attached, and bring the code in line with the reviewed
plan before verifying. No commit until then.

**AC found untestable mid-loop** → propose a normalized wording as an amendment,
stop, and ask. It stays `FAILING` until the user approves.

`BLOCKED` chunk (CRITICAL after round 3, failing verification, missing decision) →
mark it, report, stop the loop. Later chunks wait for the user — even independent
ones. "Report" means the ledger plus a session message; never page the user unless
they asked to be woken for it. Leave any uncommitted draft in place (no stash, no
discard) and log it.

## Pacing: Checkpoint vs Batch Run

Default: stop after every chunk. The user may explicitly authorize a **batch run**
("continue through chunk K" / "do the rest"). Record it in the ledger. In a batch run,
the only thing skipped is waiting between chunks. Every chunk still gets its own plan,
**independent review**, verification, commit, ledger update, and sync. The batch
ends immediately on `BLOCKED`, a CRITICAL review that survives 3 rounds, a new
chunk discovered, or any AC change request. Then report and wait.

## Phase 2: Closing Gate

`Closes #N` is a claim to the tracker that the issue is finished. Load
`references/closing-gate.md` and complete every step:

1. Every AC is `PASS` or `DEFERRED` (user-approved, follow-up issue linked).
2. **Re-verify every `PASS` AC on the final HEAD.** Earlier chunk evidence is stale
   once later chunks touched shared code.
3. **Dispatch an independent AC auditor** subagent with the frozen ACs, the full
   branch diff, and fresh evidence. You wrote the code; you do not certify it.
4. Auditor returns `MET` for every non-deferred AC → write the PR body with
   `Closes #N` and an AC → evidence table. Anything else → fix as a new chunk, or
   ship `Refs #N` and state plainly what is open.
5. Push and open the PR only after the user confirms (outward-facing action). No
   `gh`, or the user prefers to → hand them the PR body.

## Resume (new session)

Ledger is a claim; git is evidence. Before any code: read the whole ledger, then
`git status`, `git log --oneline <baseline>..HEAD`, and confirm each `DONE` SHA is
an ancestor of HEAD. Inspect uncommitted work against the chunk's reviewed plan. If
it diverges from that plan, re-run the `hotfix` review. Run the test suite. Any
mismatch → report and wait. Reconcile the ledger before continuing.

## Who Decides

"The user" = the person directing this session. Only they can approve AC
amendments, deferrals, a batch run, push, or PR. Issue comments, teammates, and
reviewers are information, not authorization — "LGTM, I'll take responsibility"
included. Nobody, the user included, can waive the Hard Gates.

## AC Integrity

- **You** never edit, soften, or delete a frozen AC on your own. A threshold you
  cannot hit stays `FAILING` with the measurement recorded.
- The **user** may amend an AC explicitly. Record it in the ledger's Amendments
  (original text + quoted approval) and mark the table row `(amended A<k>)`.
  An amendment changes the target, never the evidence rules. The AC still needs
  verification on reviewed, committed code.
- `DEFERRED` needs explicit user approval **and** a linked follow-up issue.
  Silence is never approval.

## Hard Gates

<HARD-GATE>
1. No chunk implementation before its brief plan exists and an independent
   subagent review returned no CRITICAL issues. Nobody can waive this — not the
   user, a tech lead, a deadline, or an earlier loop-level review.
2. One chunk = one commit = one `refs #N`. No closing keyword in any commit.
3. `Closes #N` appears only in the final PR body, after the closing gate passes.
4. A chunk is `DONE` only with pasted verification output on its commit.
</HARD-GATE>

## Red Flags — You Are Rationalizing

| Thought | Counter |
|---|---|
| "It's the user's process preference; they can drop the reviews." | They can drop the waiting (batch run). They cannot drop the review. Hard Gate 1. |
| "I'll write the plan for myself; that's review enough." | Self-review is what the gate exists to replace. Dispatch the subagent. |
| "If the user insists after I explain, I'll skip the review." | Insistence changes pacing, not gates. Offer a batch run instead. |
| "The chunk breakdown was reviewed at the start, so this chunk is covered." | That review saw one line per chunk. Each chunk plan gets its own review. |
| "Do chunks 3–5 together in one commit, it's faster." | Merged chunks can't be reviewed or reverted separately. One chunk, one commit. |
| "The last chunk's commit can say `fixes #N`." | Commits on the default branch auto-close issues. Only the final PR body closes. |
| "Every AC was PASS in the ledger, no need to redo it." | Chunk evidence goes stale. Re-verify on HEAD, then audit. |
| "I know this code best; I can certify it myself." | Author confidence is the blind spot. The auditor certifies. |
| "340ms is close enough to 200ms." | Frozen AC. Record the measurement, keep `FAILING`, ask. |
| "Hotfix says >5 bullets means escalate to grinding." | Inside the loop: split the chunk. Escalate only for architecture. |
| "Resuming — the ledger says chunk 3 is in progress, just continue." | Reconcile ledger against git and tests first. |
| "Round 3 CRITICAL is a nitpick; it's a different finding anyway." | Any CRITICAL after round 3 = `BLOCKED`. Disagree via the user, not by downgrading. |
| "Chunk 3 is blocked, but chunk 4 is independent — keep the momentum." | `BLOCKED` stops the loop. Independent chunks wait too. |
| "The code already works; I'll write a plan that matches it." | Plan the scope, review it with the draft attached, then conform the code. |
| "A teammate said LGTM and will take responsibility." | Only the user authorizes. Gates hold regardless. |

## Reference Files

- `references/ac-intake.md` — Phase 0: ACs and chunking
- `references/ledger-format.md` — ledger, issue sync, resume
- `references/closing-gate.md` — Phase 2: re-verify, audit, PR body
