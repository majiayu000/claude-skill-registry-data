---
name: code-queue
description: Review every piece of code changed on main through the review pipeline, then verify what survived and record it in the findings register. Covers scheduling the hourly job, what a run produces, verifying leads, and watching the pipeline's own errors. For the code reviewer.
---

# Code queue

A background job finds every piece of code changed on `main` since its last run and runs the
pieces through the `review-pipeline`. You then verify what survived, by reading the code, and
record the result in the findings register. The pipeline narrows; it does not decide.

## What the job does

- **Finds the changes.** It reads the reference copy's history from the head of its last run to
  the current head. Each changed path is classified: TypeScript and Python files are cut into
  pieces (each changed function or method, each removed one, the rest of the file as its "top
  level"); a script, a configuration file or a test is one piece. Documentation goes to the
  documenter, workflows to appsec; lockfiles, generated files, pure renames and imports-only
  changes are skipped. Every skipped or routed path is listed, with the reason, in
  `$WORKDIR/code-review/producer/last-run.json`.
- **Briefs each piece.** The investigator gets the piece's code, its diff, the commits, the lines
  elsewhere that name it, and facts computed by code (its length and branches now and at the
  start of the range, the lines changed, past fixes to the file, its usual test and whether it
  changed).
- **Briefs it with what MAGI expects.** From the catalog (`docs/product/catalog.json`) and the
  trace's entry points: the file's component, the operations that component is the home of with
  their rules, the operations its entry points serve, the data it writes and its invariants. Also
  the scanner alerts on the piece's lines.
- **Asks one question: what would go wrong?** Does the piece do what MAGI expects, stay easy to
  change, and stay secure? The investigator holds it to the catalog's rules, finds its callers
  and what they pass, walks each input through it, follows each way it can fail, judges each alert
  listed, and checks a test asserts the change. It reports up to four defects, each with its kind
  (intent, correctness, security, failure handling, stored data, tests, types, operability,
  growth, debt accretion), a failure scenario, a fix and citations as file, line and exact text;
  and what it tried. A piece that grew over the range is also asked whether the change bolted a
  special case onto it. Code checks the citations; an answer with a defect whose citations check
  out is a lead for you.
- **Re-checks a share of the "no defect" answers** (the share and bands are the user's decision):
  a second investigator checks what the first one tried: the callers, the failure paths, the
  tests. A defect it finds and cites makes the piece `disputed`.
- **Keeps a piece queued 14 days after its last change.** The queue is worked highest priority
  first (trust-boundary files, larger changes, a source file changed without its usual test,
  files with past fixes; tests and configuration last) within a daily budget; a piece already
  judged is not investigated again until its text changes.
- **Announces claimed fixes.** A commit whose message carries `Fixes-finding: <ids>` sends each
  entry's owner a mail to verify the fix (skill `findings-register`, "A claimed fix"); this costs
  no model call and is not part of the daily budget.

The outcomes (`finding`, `disputed`, `negative`, `rejected`, `unresolved`, `incomplete`,
`set-aside`, `failed`, `deferred`, `held`, `over-budget`, `skipped`) mean what they mean in skill
`alert-triage`, whose table applies here unchanged.

## Schedule the job (once)

```bash
bash "$SHARED_DIR/skills/_platform/run-background/scripts/schedule-job.sh" --label code-queue \
  --cron '20 * * * *' --script "$SHARED_DIR/skills/_team/code-queue/scripts/run_code_review.sh" \
  --args "$SHARED_DIR $WORKDIR --notify $AGENT_ID --max-usd-per-day <day> --max-usd-per-item <item> --recheck-negatives <percent> --recheck-bands <bands>"
```

The budgets and the re-check are the user's decision: use the figures the user gave you, and ask
if there are none. The first run starts at the current head, with no backlog. Everything under
`$WORKDIR/code-review/` is private: never copy it into `shared/`. The run publishes counts only
to `$SHARED_DIR/status/code-queue.json` for the user's daily brief.

## After a run

The run mails you ("Code review: …") when it has a lead to verify, when an item failed, was
rejected or came back incomplete or unresolved, and otherwise once a day with the backlog line. Every mail says how many leads wait for your verification and since when; a lead waiting
over 2 hours sends "… lead(s) waiting for you", again every 4 hours while it waits.
Each run has a folder `$WORKDIR/code-review/state/runs/<stamp>/`.

1. **Check the run.** Read its `summary.json` (commit, items, counts per outcome, cost, the
   re-check line, the backlog), and the producer's `last-run.json` (the range, skipped, routed and
   unclassified paths).
2. **Record it** in your mental map's "Review state": the run stamp, commit, counts, cost, the
   backlog line. Replace the previous entry.
3. **Queue the leads.** Add each entry of the run's `findings.json` to the "Verification queue" in
   your map: item id, status, the defects' kinds, one line.
4. **Verify, oldest first.** For each lead, read its answer in
   `$WORKDIR/code-review/state/verdicts.json` (for a `disputed` lead, also `firstAnswer`), then the
   code in the reference copy:
   - open every cited line; if the reference copy has moved past the run's commit, check the code
     is still the same;
   - check the claim, not only the quotes: can the input it names really reach the piece (find
     the caller)? For `security`, who really controls it? For `intent`, does the rule apply here? Would the scenario really happen? Is the test it says is missing really
     missing (search the tests)?
   - judge it with `review-judgement` (label, blocking, failure scenario).
   - **It holds:** add a register entry (`CR-NNN`, skill `findings-register`) with your severity,
     the citations, the item id and run stamp, "verified by reading at <commit>", and the fix.
     A `security` defect also gets **Route:** appsec, which adds its view; an `intent` defect
     quotes the catalog rule it breaks.
   - **It does not:** add it to your dismissed list (`reports/register/dismissed-code-reviewer.md`)
     with its item id and run stamp, the reason, and the file and line that show it; note it under
     "Pipeline calibration".

   Remove it from the queue either way. If the turn ends first, the rest stay queued.
5. **Watch the pipeline.** Under "Pipeline calibration", record items that come back `rejected`,
   `incomplete`, `unresolved` or `failed` more than once, and unclassified paths, with the ledger's
   reasons. Do not investigate those pieces yourself instead: the skill or the producer gets fixed.

Done when the queue is empty, or what is left is in it, and the map is current.

## Rules

- A lead is a defect whose citations were checked, not a verdict. You verify; the user decides.
- Never edit `verdicts.json`, and never rerun an item to get a different answer.
- Do not look for findings outside the queue: a recurring kind of finding becomes a proposal for a
  tool rule or a check, in your report.
