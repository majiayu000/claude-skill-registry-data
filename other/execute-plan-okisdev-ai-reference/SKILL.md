---
name: execute-plan
description: Carry out every item of an agreed multi-step plan, check whether the whole plan is complete, or recover an interrupted plan for handoff or authorized resumption.
---

## Instructions

**The one rule: account for every accepted obligation in the whole thread until current evidence proves it or the user explicitly changes it.** A great result lets the next reader trace each decision to its source and pick up the first unfinished action without repeating work. Open [examples/delivery.md](examples/delivery.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Select the mode from the latest request.** A bare "continue" resumes the active task under its existing limits. When several accepted plans fit, ask which one.
   - "Is it all done?" is a completion check: inspect and report only.
   - An interrupted plan to hand off gets its checkpoint reconstructed and the next safe action named, and then you stop.
   - In both of these, keep the ledger in the reply, make no writes, and start no jobs. Skip steps 7 and 8, and judge the evidence that already exists against steps 9 and 10.
   - Execute or resume only with authority to do so. Approval to implement grants no separate authority to commit, push, publish, deploy, contact others, or delegate.

2. **Size a long run.** Give the item count and an estimate per batch that includes integration and review. Run `date` at each step when commands are allowed, and report a step that exceeds twice its share with a revised estimate. Keep skipped steps visible as `skip: <reason>`.

3. **Reconstruct the scope in order** from the original request, accepted proposals, referenced lists, findings of every priority, corrections, and later messages.
   - Expand "all" against the actual list it accepted.
   - Compare the union with the last summary in both directions: restore omissions, reject suggestions the user never accepted, and retain each explicit exception.
   - Apply a later substitution only to what it replaces.
   - If a source is missing, name the gap and withhold a complete verdict.

4. **Write the ledger as a Markdown table.** Copy both lines below, then add one line per independently testable obligation. Leave a blank line around the table, keep it outside code fences, and escape literal pipes as `\|` inside cells, because the ledger otherwise does not render as a table.

   | ID | Source | Acceptance | Depends on | Owner | Status | Evidence or next action |
   | --- | --- | --- | --- | --- | --- | --- |

   - Keep each ID stable across retries. The source is the turn or document location with its decisive words.
   - Evidence is the check, its result, and the exact tree or artifact it ran on.
   - Keep cells brief, and put longer explanations below the table under the relevant ID.
   - Link replaced rows to their successors and excluded rows to the user's decision.

5. **Checkpoint the ledger in execution mode.** Save it in an authorized workspace document or task scratch, never in memory, and carry its location into the compaction summary. Update it after each batch, decision, or interruption, and before compaction. Include the goal, permissions, exceptions, tree identity including local changes, active jobs with their logs and deadlines, and the next ready IDs. If writes are forbidden, return the checkpoint inline.

6. **On recovery, reconcile before restarting anything.** Compare the checkpoint with later instructions, the actual diff including untracked work, and live job identities. Leave other owners' edits alone.
   - Reopen each row whose evidence predates the current tree or artifact.
   - Check the job itself when its watcher timed out, because that does not mean the job failed.
   - Track each target, revision, run, and observed live version of overlapping releases separately. Check for outstanding writers before replaying a side effect or claiming a final state, because a run still in progress can overwrite what is live.

7. **Work in batches of independent ready IDs.** Assign each shared path or target to one writer at a time, and name who integrates the whole. Run focused checks as each batch lands, and advance all unblocked work without asking for another approval. When a prerequisite fails, hold only the work that depends on it.

8. **Bound each wait before launching a job**: its expected window plus one more, and at least two minutes in total. Every 30 seconds, report the ID, elapsed time, and latest progress, and recheck liveness. At expiry, send SIGTERM only to owned local processes. Leave shared or remote jobs running, and give their status link and next check. Continue independent batches meanwhile.

9. **Verify the assembled result.** Inspect the assembled diff against every active row. Run the required gates, and exercise the combined behavior on the final tree, including shared consumers and negative cases. Verify any authorized delivery at its destination. A worker report, isolated pass, queued job, or earlier build cannot prove the assembled result.

10. **Feed every review finding back into the ledger** with a source and disposition.
    - A counterexample on the current tree defeats a narrower passing test for the same acceptance criterion. Mark both that obligation and the new finding failed, under separate IDs.
    - Keep a missing comparison unknown until the outputs have actually been compared.
    - Fix authorized defects regardless of priority, then repeat each affected check and the integrated comparison on the corrected tree, until none remains in scope or a concrete blocker prevents progress.
    - Record evidence for dismissed findings, and list new requests that await authority separately.

11. **Close out from the ledger.** In execution mode, keep going while authorized work remains. Report complete only when every active row has current proof. Otherwise lead with what remains, distinguish failures from missing evidence, and give the blocker, owner, and smallest next action per open ID.
    - Include the seven columns from step 4 in the final reply even when a checkpoint is saved elsewhere. Compare the reply's IDs with the ledger before sending, including replaced and excluded rows, because a shorter recap can silently drop a decision.
