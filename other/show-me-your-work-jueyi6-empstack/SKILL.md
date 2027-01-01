---
name: show-me-your-work
description: Log each decision in long unattended work so a reviewer can audit it.
disable-model-invocation: true
---

# Show me your work

Keep one canonical decision log per task: a TSV file, one row per decision, every cell on one line. `references/decision-log-template.tsv` holds the header row.

- **ts.** ISO8601 timestamp.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words, not a principle's jargon tag.
- **evidence.** A pointer that proves it, never prose: commit SHA, PR number, `file:line`, or a trace, screenshot or output path.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

```
ts	phase	decision	why	evidence	result
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a subagent's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Start the log

Keep it uncommitted at `.empstack/<task-slug>.tsv`, which git ignores.

- A reviewer needs the trail to trust the result → keep it at a tracked path from its first row, such as `decisions.tsv` in the work dir, and commit it.

## Log a row

1. Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker found, a gate fixed. A loop logs one row per iteration.
2. Write each entry as you would tell a teammate, in plain words (`../unslop/SKILL.md` applies). Prefer evidence that committed scripts produce over hand-made one-offs (**build-the-lever**).
3. Append with `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. It stamps `ts`, writes the header on first use, strips stray tabs and newlines, and prefixes any cell starting with `=`, `+`, `-` or `@` with a single quote. A bare `printf` works too if it cleans generated or user-supplied cells the same way.

The log is append-only. A wrong call gets a new row that supersedes it.

## Runs and `start` rows

A run is one agent conversation, its later turns and any summary of it included. A pickup, a replacement agent or a new chat starts a new run.

1. Each time a run comes back to a log in a later turn, it first reads the last rows to see whether another run wrote since.
2. A run's first row in a log that already has rows has phase `start`, and so does its first row after another run's `start` row.
3. A `start` row names the `ts` range of the rows before it that this run did not write, and its evidence names this run, such as its agent id. Phase `start` means nothing else.

## Audit the log against the transcript

Before handing back, check that the log told the truth.

1. Read this run's transcript, found as `../recall/references/reading-history.md` says.
2. Walk this run's rows against what happened. Its stretches begin at each of its `start` rows, or at the first row if it created the log, and end at the next `start` row of another run. Each row must map to a real decision or action, and its evidence must resolve and show what the row claims.
3. Add a row for each fork, pivot or abandoned approach that shaped the work but is not logged.
4. Correct the log, not the story. A row that records no real decision or action, or whose claim or evidence is wrong, gets a superseding row with what happened and a pointer that resolves. Every existing row stays, an invented one included.
   - A row outside this run's stretches → not audited. If this run's own work shows one is wrong, supersede it like any wrong call.

## Review the trail

1. Before handing back, spawn a subagent with `Switch: trail reviewer`. Self-review is not a substitute. It reads the trail and the run's transcript, without redoing the work, and flags what the user should look at:
   - decisions logged with weak or absent evidence
   - verification skipped, or claimed without proof in the transcript
   - choices that look risky in hindsight (premature, scope-creeping, papering over a symptom)
   - gaps a casual skim would miss
2. End every reply for a run that produced a trail with an "Attention" section, its heading in the reply's language. Its first line is always the reviewer's model on its own (`reviewed by <model>`), then each flag, pointing to specific rows or moments. "No flags" is a valid list.
