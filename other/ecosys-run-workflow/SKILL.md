---
name: ecosys-run-workflow
description: Run and test ecosys — the deck-driven, multi-cell-capable sibling of ecosim-run-workflow. Build or derive a deck, probe it on the login node, materialize and validate an ensemble, submit and monitor, read the verdict and score against the case's targets cell by cell. Use for "run an ecosys experiment/probe/ensemble", "build an ecosys deck", "set up ecosys cases", "submit the ecosys runs", "run an ecosys transect", "why did my ecosys case fail or go NaN", "score the ecosys run", or any ecosys Phase-0/Phase-5 work. Encodes the traps that cost real compute — the lateral switch on a multi-cell grid, the closed bottom boundary, a NaN state that exits 0, and a verdict that reads one cell.
visibility: public
category: calibration
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [ecosys]
  summary: "ecosys's Phase-0/Phase-5 procedure — the deck as the case, deck building and probing, ensemble materialization and validation, submission through the run ledger, the verdict, and per-cell scoring."
---

# ecosys-run-workflow — run and test ecosys

ecosys is a process-based soil, plant and atmosphere model in Fortran, run as one serial process per case whatever its number of grid cells. Neither `offline-testing-workflow` (CIME and FATES) nor `ecosim-run-workflow` (one namelist) transfers: an ecosys case is a **deck**, a directory holding a runscript and every file it names, and its output is a set of text files, one per cell, plant slot, tape and year. The model notes every ecosys case needs (what each deck file sets per cell or for the grid, the calendar, planting, the multi-cell traps, the output traps) are in `use_cases/Ecosys_template/README.md`, section "Model notes"; this skill is the procedure and points there rather than repeating them.

## Step 0 — source the site config

```bash
source use_cases/<Model>_<Case>/config/<case>_config.sh    # auto-sources a2mc_noncime_config.sh
```

> **If an AGENT is running this, join the `source` to the command that needs it** — `source … && <command>`. A harness gives each shell call a fresh process, so a config sourced on its own is gone by the next call. Full statement: `AGENTS.md` §"Source the config and run in the SAME command".

The site config sets the checkout (`A2MC_MODEL_PATH`), the archived binary and its SHA256 (`A2MC_ECOSYS_BINARY`, `A2MC_ECOSYS_BINARY_SHA256`), the base deck (`A2MC_ECOSYS_BASE_DIR`), the runscript's file name (`A2MC_ECOSYS_RUNSCRIPT`), the run template, the account and the walltime. A run binds the ARCHIVED binary, never the one in the checkout ([[feedback_bind_runs_to_archived_binaries]]).

## Step 1 — the case is a deck, written through one surface whose address picks the file

- **A case directory is a copy of the base deck** with the ensemble member's values written in, plus a `submit.sh` rendered from `models/ecosys/runtemplates/hpc_standalone.sh.tmpl` and an `ecosys_runscript.txt` naming the runscript (`EcosysBackend.create_case` in `models/ecosys/backend.py`). It holds one copy of the deck: the materializer's nested copy is folded into the case and removed.
- **The deck is one surface, and a row's canonical id says which file it writes** (`resolve_address` in `models/ecosys/backend.py`, the one parser the writer, `read_list_value` and the ensemble validator share). A list row's `name` and `pft` columns join into the id:

  | writes | id | list row (`name`, `pft`) |
  |---|---|---|
  | a plant-type field, one slot | `VCMX_3` | `VCMX`, `3` |
  | a real scalar of the site file (records 1-4), such as the natural water table `DTBLIG` or the bottom boundary `RCHGDG` | `DTBLIG` | `DTBLIG`, blank |
  | layers a to b of one soil file's per-layer row | `SCNV_s056129_L1-4` | `SCNV`, `s056129_L1-4` |
  | the same, as a FACTOR on each layer's base value | `SCNV_all_Lall_x` | `SCNV`, `all_Lall_x` |

  `all` is every soil file the topography file names and `Lall` every layer a file reads; a factor reads 1.0 as its baseline. A plant slot reads one plant-type file in every cell (`plant_type_file` in `models/ecosys/deck.py`), so a plant value cannot differ between cells of one run; a soil value can, by naming the cell's soil file.
- **Refused, each with its reason:** a factor over a layer holding -1 (the soil file's "unknown, the model estimates it" sentinel: write absolute values into the base deck before sampling it), two rows writing the same layer of one file, an absolute read of layers that differ (sample a factor instead), a site flag, vector or name, and a soil file named `all`. Do not mark a factor row `mode: multiplier`; that mode is the materializer's, for NetCDF bases, and it refuses a deck.
- **Topography and every other deck file stay deck-building choices**, made before any ensemble with the template's scripts (Step 2).
- **Start the base deck's output control from `use_cases/Ecosys_template/case_template/`**: the model sample's daily files, with soil water switched on for every layer. The sample's own `dw` writes four layers only, and a quantity a run did not write needs the run again.

## Step 2 — build or derive a deck, and record what it is made of

1. **Start from a deck that runs**: the model's sample (`examples/sample_run/` in the checkout), or a deck reconstructed from a published configuration. Record where every value came from (the site's data, the sample, a choice) in a `deck_manifest.json` beside the deck: a value nobody chose deliberately can decide the result.
2. **Derive variants with the template scripts**, copied into the phase's own `phase_results/{stem}/` (`use_cases/Ecosys_template/scripts/README.md`):
   - `split_deck_into_one_cell_decks.py` — a multi-cell deck's uncoupled twin, one one-cell deck per cell;
   - `set_rooting_depth_and_fixation.py` — the rooting layer of named soil files, and one plant-type file's N2-fixation flag, one deck per value.
   Both edit bytes, so the files' line endings survive, and write a manifest of what changed.
3. **For a multi-cell deck, decide three things deliberately** (the reasons are in the template README's "Multi-cell and transect runs"):
   - never uncouple it with `NCNG` 3; build one-cell decks instead;
   - set the site file's bottom boundary `RCHGDG` for the soils you mean: 0 closes the bottom of every cell's column;
   - give every soil file the same layer depths, since layers are paired by index across cells.

   Before writing what sets one cell apart from another, list the cells' inputs with the template's `use_cases/Ecosys_template/scripts/deck_cells_table.py`: one row per cell with its widths, aspect, slope, initial snow and soil file under the names the reader gives them, and a last line naming every field that differs between the cells listed. Save its output in the stem folder that makes the statement.

## Step 3 — probe it before spending the allocation

Run a copy of each new deck for its first scene's first weeks on the login node, with the archived binary and the stack limit raised (`ulimit -s unlimited`; the template does the same, since the default stack cannot hold the model's static arrays). Cut the copy's runscript to its first scene and give that scene's options file an end date some days in (line 2, `DDMMYYYY`). The template's `use_cases/Ecosys_template/scripts/probe_deck_first_days.py`, copied into the phase's `phase_results/{stem}/`, does all of this for each deck and writes what it found to a JSON file: the exit status, every per-cell file holding a NaN, and each cell's first day past the snow-drift threshold. Then:

- check every value of its daily files for NaN (`grep -l -i -w nan outputs/*.txt` names the files holding one);
- make sure the probe reaches the condition it is guarding against — a snowpack deeper than the drift threshold, a thaw, a planting date — or it tests nothing;
- make sure it has files to check: a deck whose first scenes write no daily output (to save the files of a long spin-up) gives the probe none, and its report of no NaN then means nothing; pass `--output-on`, which gives the cut scene the output entries of the deck's first scene that writes any;
- run `python scripts/extract_ecosys_outputs.py --run <probe dir> --runscript <runscript>`: it checks the output registry against the files the run wrote, and names any it cannot describe.

## Step 4 — an ensemble: sample, materialize, validate, smoke

1. **Sample and materialize** through the shared adapter path (`onboard-model` step 14): `scripts/create_adapter_parameter_sample.py` writes the design matrix from the case's parameter list, and `scripts/materialize_adapter_ensemble.py [--baseline]` writes one case directory per row through the backend.
2. **Check the parameter list against the knowledge base**: `python tools/check_ecosys_tested_params_in_kb.py --param-list <list> [--targets <targets.yaml>]`. The setup gate (`tools/check_setup_ready.py`) runs it before Phase 0.
3. **Validate what was written before submitting**: `python scripts/validate_ecosys_ensemble.py [--expect-baseline] [--targets-file FILE]` checks the decks, the sampled values in whichever file each id addresses (a factor against the base value times the cell), that nothing else changed, the bounds, the baseline, the run scripts and the output switches the targets need; a design that cannot be written as listed (two rows on one value, a factor over the sentinel) exits 2 before any case is read.
4. **Smoke run at the list's corners**: `python scripts/run_ecosys_smoke_ensemble.py --run-root DIR [--dry-run]` stages two cases, every parameter at its lower bound and every one at its upper, reads them back with `scripts/validate_ecosys_ensemble.py`, and submits them; with `--dry-run` it stages and checks them only, so they can be run in a packed gate's worklist (Step 5). Both must reach the end before the full ensemble goes.

## Step 5 — submit through the run ledger, then watch

- **One run or a probe batch**: make each case through the backend (`create_case`, or the template scripts' `--run-root`), copy its `submit.sh` into the phase's `phase_results/{stem}/submit_scripts/` (copy, never move), and submit with `tools/submit_run.py`, which registers the run in the case's `memory/run_records_r{RR}.json` as it submits:

  ```bash
  python tools/submit_run.py --case-dir use_cases/<Model>_<Case> --round <R> --cycle <C> --case <case name> \
      --stem <phase_results stem> --purpose "<what this run is for>" --differences "<base> EXCEPT <what> = <value>" \
      --binary "$A2MC_ECOSYS_BINARY" --run-dir <case dir> -- <case dir>/submit.sh
  ```
- **An ensemble**: measure the partition first (`tools/check_partition_health.sh --capacity <partition> <n cases>`). Where the shared partition can take the round, `backend.submit_ensemble` submits one serial job per case. Where it is contended, run the round node-packed with the model template's launcher, `use_cases/Ecosys_template/case_template/submit_ensemble_packed.sh`, copied into the case's `case_template/` with its `<<< SET` lines set: one node-exclusive allocation per array task, each worker taking the next case directory of a worklist (`scripts/ecosys_worklist.py` writes one) and running that case's own `submit.sh`. A case peaks at a few hundred MB, so memory bandwidth, not memory, limits how many share a node: gate one node first, on a worklist that holds the baseline, and read each case's pace from its `ecosys.log` against a case run alone before sending the rest. Two template scripts, copied into the Phase-0 stem, carry the packed run's record: `use_cases/Ecosys_template/scripts/gate_progress.py` reads every worklist case's current year, markers and newest water file each poll, one line for a `Monitor` and one CSV row per case for the pace, and given `--years FIRST LAST` and `--full-run-hours H` (the slowest case's full-run hours that `pace_from_probe.py` writes) the line also carries the slowest case's projected end at its pace so far and at that estimate, the two ends of the range; `use_cases/Ecosys_template/scripts/archive_run_tracking.py` writes the submission into the stem's `run_tracking/`, `pre` (launcher, config, a case's run files, worklists, every case's run line) before the `sbatch` and `post` (start lines, case times, failures, the watcher's state and digest) as the run ends.
- **Walltime**: a case is one process for every cell, and lateral coupling serialises the cells' work into that process. Set `A2MC_HPC_WALLTIME` from a probe or the smoke run, not from a one-cell run when the deck is coupled. For a packed round, measure the packed pace before sizing the allocation rather than requesting the queue's maximum, which waits longest: two half-hour debug-QOS jobs, one running copies of the gate's cases through the launcher and one running a copy of the baseline alone, each stopped at a cap (`A2MC_PACKED_CASE_TIMEOUT_S`, `A2MC_PACKED_RESERVE_S`), give the slowdown as the baseline's days simulated alone over packed. Give each probe its own run root (`A2MC_OUTPUT_DIR`) and repoint each copy's `submit.sh`, which names its case directory by absolute path: the launcher keeps claims under the run root by case name and never reclaims them, so a probe claiming under the round's root would make the real gate skip those cases. Record each probe's last day with `gate_progress.py --once --csv`; then `use_cases/Ecosys_template/scripts/pace_from_probe.py`, copied into the Phase-0 stem, writes the slowdown and what a full run takes: from a full solo run's hours (`--solo-hours`) or, without one, from the solo probe's own pace (`--probe-seconds`, `--end-year`), which is the first years' pace and a lower bound, since later years can run markedly slower. The launcher's cap and reserve default to the allocation's own limit, so a shorter allocation needs no other setting; a reserve longer than the allocation claims nothing, and the launcher warns.
- **Watch it** with `arm-hpc-monitoring`: a nohup'd `tools/watch_slurm_array.sh -j <job> -n 1 -s <state file> -i 300 -X '<settle command>'` per job, whose end hook settles the ledger (`tools/record_run_status.py settle --job-id <job>`); a `Monitor` on the watcher logs AND each case's `ecosys.log`, named by explicit paths (a glob expands before the files exist and watches nothing); and `tools/check_watcher_state.py` on the state files, the heartbeat that shows the watcher itself is alive.
- **The progress signal** is `ecosys.log`'s `NOW EXECUTING DAY 1 OF YEAR <y>` line. Filter for errors too (`Fortran runtime`, `Program received signal`, `Segmentation`, `forrtl`, `Killed`, `OOM`, `TIMEOUT`), and check the newest daily water file for NaN on a timer, because a NaN state writes no error.
- **`CONVERGENCE FOR WATER UPTAKE NOT ACHIEVED` is a warning, not a failure** (`f77src/ecosys_core/uptake.f:777`). A run printing many of them goes on, more slowly; judge it by its log's latest write time and day, not by the warnings.

## Step 6 — what "done" means

- The run template writes `A2MC_STARTED` at the start, `A2MC_FAILED` on a non-zero exit or a missing last output file, and `A2MC_COMPLETED` at the end. `check_case_status` returns COMPLETED only when the last scene's first-cell soil file also holds a full year of rows and no NaN (`ran_to_the_end` in `models/ecosys/backend.py`). **Exit 0 is not the verdict**: a NaN state runs to the end and exits normally.
- **The verdict reads the first cell's file only.** On a multi-cell deck, check every cell's files after the run ends: their count against cells × slots × tapes × years, and `grep -l -i -w nan outputs/*.txt`. Record both in the stem folder.
- **A job script that does not write the markers** (a hand-written one, not rendered from the template) makes the ledger's settle read the run as failed. Render every submit script from the run template.
- **What is still to run**: `python scripts/ecosys_worklist.py`, for a resubmission after failures.

## Step 7 — score and read, cell by cell

- **One case**: `python tools/ecosys_evaluate_case.py <case_dir> --targets use_cases/<Model>_<Case>/validation/targets.yaml` scores it through the backend's own reductions; on a multi-cell deck every target names its `cell` (`use_cases/Ecosys_template/validation/targets.yaml`).
- **A daily series against a measured one**: `reduce: daily_series` with `observed: 1.0` (the sentinel the shared scorer recovers the cost from), `variable` (one column, or a list with `combine: mean|sum`; soil temperature is the mean of `TMAX_SOIL_<k>` and `TMIN_SOIL_<k>`), `tape`, `cell`, `window` [first, last] ISO dates, `observed_series_file` (`date,value[,censored]`), and as needed `years`, `metric` (nrmse by default), `sim_scale`/`sim_offset`/`obs_scale` (a sign or unit: `WTR_TBL` is negative downward; `CO2_FLUX` is a running total into the soil in g C m-2, differenced to a daily value because the registry says it is cumulative) and `censored_beyond` (below or above an instrument's limit, scored by `censored_cost` in `tools/cost_functions.py`). `EcosysBackend.daily_series` returns the aligned series a figure should draw; `tools/validate_model_targets.py` checks the series file and the sentinel (G11, G12).
- **The ensemble**: `scripts/extract_flat_ensemble_targets.py` writes the Y matrix and `tools/screen_model_ensemble.py` ranks it (`phase2-screening` Step 1).
- **The series behind each score**: `python scripts/extract_ecosys_trajectories.py --first 1 --last N --out <phase_results/{stem}/trajectories.npz>` (`phase3-diagnosis`).
- **Against the case's validation data**: `python tools/ecosys_validate_against_observations.py --case use_cases/<Model>_<Case> --run baseline=<case dir> --out <phase_results/{stem}>/validation --mode diagnostic|validation`.
- **Against a per-cell reference table** (a published run's per-cell output, field data mapped to cells): the template's `compare_cells_with_reference.py`, copied into the stem folder.
- **Read the output registry before trusting a column** (`docs/ecosys-knowledge-base/ecosys_output_info_8e15619.yaml`): its units, whether it is per cell or per whole grid (`area_basis`), and what it really holds; the template README lists the columns whose names mislead.

## Footguns, collected

- `NCNG` 3 on a deck of more than one cell: NaN once a snowpack passes the drift threshold, with no error and exit 0.
- `RCHGDG` 0 closes the bottom of every cell's soil column; cutting roots or adding rock then makes a soil wetter.
- A soil file that gives field capacity and wilting point starts each layer from its `THW` code only: the saturation of layers below the water table at the start of a run happens in the branch for estimated soils (`f77src/ecosys_core/hour1.f:812-845`, against `starts.f:1093-1104`). Write `THW` 2 below the initial water table to start the same.
- A target without `cell` on a multi-cell deck is refused; a target naming a cell the deck lacks is refused.
- The verdict checks one cell's file; a multi-cell run's other cells need checking by hand.
- The sample's output control writes four soil layers; start from the template's.
- Files from the sample and from published decks can end lines with carriage returns; edit bytes.
- A `Monitor` armed with a glob before the files exist watches nothing.
- A year divisible by 4 has 366 daily rows, with no century rule.

## Related skills

- `onboard-case` (a new ecosys case, from `use_cases/Ecosys_template/`), `phase0-design` and `phase5-testing` (the phases that run this), `arm-hpc-monitoring` (Step 5), `restart-adapter-ensemble` (failed members of an adapter ensemble), `phase3-diagnosis` (Step 7's series), `query-knowledge-base` (before reasoning about a mechanism), `model-evolution` (a change to the model's source).

## Notes

- **Branch fit:** `adapter-kit` and the public non-CIME line; ecosys is not a CIME model.
- **Scope:** daily tapes only; the backend does not read the hourly tapes yet.

