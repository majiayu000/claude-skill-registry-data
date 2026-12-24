---
name: run-analysis-eval-builder
description: "Turn a recorded GE Analyze analysis into a run-analysis eval case (packages/plugins/run-analysis/evals): stage its inputs, keep its report as the oracle, add the owner's notes on what it got wrong as the case's own rubric rows, score its baseline and regenerate the tasks. Use when the owner points at an analysis with room for improvement, e.g. 'make analysis a0f36a11 an eval case' or 'add these flaws to the Argon case'."
---

# Add a run-analysis eval case from a recorded analysis

A case is one recorded GE Analyze analysis. `snapshot.py` stages exactly what the app staged for
it (through the app's own `stage_plugin_run`), keeps its report as the task's oracle and records
the skill's plan for those inputs (`plan.json`), which sets the task's steps: one per agent the
plan names. The owner's notes on what the report got wrong become the case's own rows
(`criteria.toml`), graded beside the shared rubric. Its baseline is that report's own score.

**Input:** an analysis id (8 characters are enough) and, when the owner has them, their notes on
what was weak. The slug is `ra-<first 8 characters>`.

Below, `E=packages/plugins/run-analysis/evals/generator`, run from a general-environments worktree
holding a link to the root `.env` (`ln -s ../../.env .env`; it is gitignored). `/tmp` is off limits.

## Steps

1. **Worktree.** Fast-forward the root `main`, then work in a worktree under `.worktrees/` on a branch
   `evals/ra-<id8>`.
2. **Snapshot.** `uv run python $E/snapshot.py --analysis <id> --out $E/cases/ra-<id8>`. It prints the
   staged file count and the plan's agent count; a report of another target is refused. Add
   `--holdout` when the owner wants the case kept out of tuning (a label only).
   A case built from an answer key instead of a recorded analysis uses `--jobs <id...>` (all from one
   submitter) and a descriptive slug such as `contrast-<task>`. It has no report, so steps 4 and 6's
   baseline and oracle do not apply; its rows are the answer key, confirmed by the owner as in step 3.
   Unlike notes on a recorded report, they name the models, values and files the key verified, since
   a judge cannot check a generic version and the analyst never sees them.
3. **Notes into rows.** Turn each note into one row of `$E/cases/ra-<id8>/criteria.toml`, in the
   schema of `$E/rubric/criteria.toml` (dimension, type, weight, applies, description) plus a
   `source` naming the note, its date and the analysis. Phrase each as a general habit: never the
   task names, file names or answers from that run. A habit the report should have shown is a
   positive row in its dimension; a mistake it must not repeat is a `hazards` row with a negative
   weight. **Show the rows to the owner and wait for an explicit yes**: an agent never adds a flaw
   row on its own. Then `snapshot.py ... --criteria <rows file>` (or write the file directly).
4. **Baseline.** Grade the recorded report once with the agreed judge and write its baseline:
   `CLAUDE_CODE_OAUTH_TOKEN=... uv run python $E/score.py --analysis <id> --case $E/cases/ra-<id8>
   --judge claude-code --model claude-sonnet-5-5 --work ~/.cache/run-analysis-evals/scores`. The
   judge is from another family than the analyst. Its token comes from the keychain at launch
   (`subscription-auth` skill); never write it to a file.
5. **Regenerate.** Bump `version` in `$E/bundle.toml` first (every task embeds it), then
   `uv run python $E/generate.py`, then
   `uv run pytest packages/plugins/run-analysis/tests/test_eval_generator.py`; the staleness test
   proves the committed tasks match.
6. **Prove the task.** Harbor's `nop` agent on `packages/plugins/run-analysis/evals/tasks/ra-<id8>` on
   beast scores 0.0. The `oracle` exists only when the current skill version wrote the report
   (`report_producer` in `case.toml`): an older version's report fails today's check, so it is the
   baseline only. When there is one, it should land within judge noise of `baseline.json`; a larger
   gap means the grader and `score.py` disagree: fix that before anything else.
7. **PR.** Follow `CLAUDE.md`'s Git rules (one headless review, the gate, push, PR). The owner merges.
8. **Report.** The slug, the agent count and steps, the case's rows, the baseline and the oracle and
   nop scores.

## Reading a case over time

After each skill version, run the dataset on the platform (about three trials per case before
calling a change real) and read each case's leaderboard row against its `baseline.json`. A case
whose rows the new version satisfies, without new hazards, is the signal the change helped.
