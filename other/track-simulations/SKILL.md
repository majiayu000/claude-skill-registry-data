---
name: track-simulations
visibility: public
category: calibration
description: Keep a case's record of its simulations true — the per-round run ledger and the simulation table generated from it — from the moment a run is submitted to the moment its verdict and score are in. Use when a run is about to be submitted, has just ended, was cancelled or resubmitted, or when asked "which runs has this case made", "what ran on which binary", "is the simulation table current", "register this run", "settle the runs", "why is this run missing from the table". Routes to the tools that already do each step; it adds no procedure of its own.
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [process]
  summary: "Where a case's run ledger and simulation table are, and which tool writes each row at submission, at the end of a run and at scoring."
---

# track-simulations — a case's record of what it ran

A run that is not in the case's record cannot be reproduced, compared or cited. The record is written by tools at the moment each fact is known, never by hand afterwards.

## What the record is

| File | What it holds | Written by |
|---|---|---|
| `use_cases/<Model>_<Case>/memory/run_records_r{RR}.json` | the run ledger of one calibration round: each run's case, base, parameter values, job, binary, the scheduler's and the model's state, and its score | `tools/submit_run.py`, then `tools/record_run_status.py` |
| `use_cases/<Model>_<Case>/memory/SIMULATIONS_r{RR}.md` | the round's simulation table, generated from the ledger | `tools/record_run_status.py`; never edited by hand |

The ledger is a record of what happened. It is not curated knowledge: the interpreted result of an experiment (the hypothesis, the lesson) goes to the case's gained knowledge through its own gate (`curate-knowledge`).

## The steps, and the tool for each

1. **Submit and register in one step.** `python tools/submit_run.py --case-dir use_cases/<Model>_<Case> --round <N> --cycle <N> --case <run name> --stem <phase_results stem> --purpose "<what the run is for>" --differences "<base> EXCEPT <what> = <value>" --binary <archived binary> --run-dir <dir> -- <the scheduler's arguments>`. It refuses a submission without the purpose, the differences, the binary and the run's location, and a run on a binary the round does not name. The model's run skill gives the model's own arguments.
2. **Watch it.** `arm-hpc-monitoring`, or `arm-local-monitoring` where there is no scheduler.
3. **Settle it when it ends.** `python tools/record_run_status.py settle ...` reads the model's own verdict, not only the scheduler's state, and regenerates the table. Its other commands are `list` and `table` (read the ledger), `check` (is the record consistent), `refresh`, and `upsert` (write one record directly); `--help` on each gives its arguments.
4. **Recover what failed.** `restart-adapter-ensemble` classifies why cases died and relaunches only those; each relaunch is registered again by step 1.
5. **A full Phase 0 ensemble** is recorded in the Phase 0 results folder's `run_tracking/`, as `phase0-design` says, not row by row in the ledger.

## Checks that hold the record

- At submission, under Claude Code: a bare scheduler submission is refused and pointed at step 1.
- At the end of a turn, under Claude Code: a turn is held while a case's ledger, table or state is behind its work.
- At commit, under any harness: `tools/check_phase0_run_tracking.py` for the Phase 0 record.
- Under a harness that runs no hooks, run step 3 yourself after every run ends, and before quoting any run's state.

## Footguns

- **Editing the table by hand.** It is generated; the next settle overwrites the edit.
- **Quoting a run's state from an earlier reading.** Read it again, and say when it was read.
- **Taking the scheduler's "completed" as success.** Each model's run skill names the model's own verdict.

## Cross-references

- The model's run skill (`ecosim-run-workflow`, `pflotran-run-workflow`, `ats-run-workflow`, `dvmdostem-run-workflow`, `ecosys-run-workflow`) for how a run is assembled and what its verdict is.
- `phase5-testing` and `calibration-discipline` for when in a cycle each step is owed.
- `tools/round_binary.py` for which binary a round's runs must use.

## Notes

- **Branch fit:** the non-CIME line. The CIME line has a skill of the same name over its own tools; the ledger's layout is this line's.

