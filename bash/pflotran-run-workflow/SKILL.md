---
name: pflotran-run-workflow
description: Run and test PFLOTRAN — the deck-driven counterpart to ecosim-run-workflow. Design a probe or ensemble, write perturbed input decks, assemble case directories, submit, and score against *-mas.dat columns. Use for "run a PFLOTRAN experiment/probe/ensemble", "set up PFLOTRAN cases", "submit the PFLOTRAN array", "why did my PFLOTRAN cases fail", "score the PFLOTRAN run", or any PFLOTRAN Phase-0/Phase-5 work. Encodes the traps that have already cost a result — the observation clock's offset from the model clock, an aggregate score hiding a per-target inversion, and a V0 gate that licenses less than it appears to.
visibility: public
category: calibration
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [pflotran]
  summary: "PFLOTRAN's Phase-0/Phase-5 procedure — deck as parameter file, case assembly, submission, and scoring against *-mas.dat. The non-CIME, non-namelist sibling of ecosim-run-workflow."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_pflotran_tested_params_in_kb.py   # check 44: a staged parameter list's parameters are in the knowledge base
    when: commit
    blocks: false
    args: --only S1,G1,G2,G3,K1,W1
---

# pflotran-run-workflow — run and test PFLOTRAN

The PFLOTRAN counterpart to `ecosim-run-workflow`. Neither `offline-testing-workflow` (CIME/FATES) nor `ecosim-run-workflow` (namelist-driven) transfers: PFLOTRAN's **parameter file is its input deck**, its outputs are **`*-mas.dat` columns with no NetCDF history tape**, and a case directory is a deck plus the static files that must sit beside it.

Everything below is either read from `models/pflotran/` or has already cost a result at least once. The citations are the evidence, not decoration.

## Step 0 — source the RIGHT configs

```bash
source use_cases/<Model>_<Case>/config/<case>_config.sh    # auto-sources a2mc_noncime_config.sh
```

> **If an AGENT is running this, join the `source` to the command that needs it** — `source … && <command>`. A harness gives each shell call a fresh process, so a config sourced on its own is gone by the next call, and the script then reports its variables unset as though nothing had been sourced. A human at a terminal is unaffected. Full statement: `AGENTS.md` §"Source the config and run in the SAME command".


**`a2mc_config.sh` is the CIME/FATES one and is the wrong file here** ([[feedback_two_machine_configs_cime_vs_noncime]]). Since v2.306 the site config loads the right machine config itself and repairs a wrong choice, so one command is the whole chain — but it cannot *unset* the ~45 ELM-FATES variables a mistaken `a2mc_config.sh` left behind. A variable count well above the case's clean one means start a fresh shell.

## Step 1 — the parameter surface is the DECK, and there is only one

| surface | file | status |
|---|---|---|
| primary | `pflotran.in` — cards addressed by **block path** | perturbed per case |
| database | `savannah_river.dat` — thermodynamic Keq/stoichiometry | **fixed input, NOT calibrated** |

`write_parameter_file` raises `NotImplementedError` for `surface="database"`, and the reason is a decision, not a gap: the database has **no calibration knob in the current parameter list**, whose own EXCLUDED section says "the DATABASE is fixed input". Adding one is a design change, not a flag.

**A parameter is a card, addressed by block path**, and its canonical id is `{name}_{group}` per the param list's own convention — `RATE_CONSTANT_Glass_FB`, `M_all3`, `PERM_ISO_Bolitic`. The grouping axis is **`region`**, a *string* axis: a tool that coerces the axis to an int raises on this list.

**Where the docs and the source disagree on a card name, the SOURCE name wins.** That rule was established by a 95% agreement audit of the mined registry (314/329) which turned up two upstream doc typos. Some cards are also **`writable: False`**; a parameter list naming one produces a case that silently ignores it.

**Bounds are `provisional:` by construction** unless refined — the seed was default-anchored, not literature-derived. Say so in `bound_source`; do not imply a provenance the row does not have.

**Draft, then check the list with the shared tools.** `python scripts/model_generate_bounds.py --model pflotran` (site config sourced) writes one row per sub-address of each card the writer has an address rule for, with the deck's value as the row's `baseline` and provisional bounds around it; a seed name with no writer rule is listed in the file's header instead. `python tools/check_param_list_against_base.py` checks the agreed list against the deck, and `python tools/check_pflotran_tested_params_in_kb.py --param-list "$A2MC_PARAM_LIST_FILE" --targets "$A2MC_VALIDATION_TARGETS"` checks that each sampled parameter is set by the knowledge base's example deck, is a graph node with a mechanism and a route to a scored output, has a cited seed entry and a wiki page, and that the seed's citations resolve at the profile's commit. The commit hook runs it on a staged list (advisory) and `tools/check_setup_ready.py` fails on it before Phase 0. `baseline` is the deck's value, where this case starts; `default` is the model's own value, for reference.

## Step 2 — write decks, then assemble cases

`create_case` makes the case directory `A2MC_OUTPUT_DIR/<case>`, the same key every adapter backend reads. `param_file` is the **perturbed deck**, not a template to copy: the generic drivers write it with `write_parameter_file` directly at `A2MC_OUTPUT_DIR/<case>/<deck name>`, and a deck written anywhere else is copied there under its own name, as EcoSIM stages its parameter file. `create_case` then stages the static, per-round-constant files beside it.

So `create_case` needs `config["A2MC_BASE_PARAM_FILE"]`, which names the **base case directory** where the mesh, restart, rainfall and database live. It raises `KeyError` without it. A case that stages the deck and forgets the database is not the case you designed.

**A new case builds its base case directory from the template.** `use_cases/PFLOTRAN_template/case_template/pflotran.in` is an example deck (the miniLEO case, contributed by Jianwen Du) to copy and change; `BASE_CASE_MANIFEST.md` beside it lists the files a deck names and the command that lists your own; and `parameters/pflotran_example_param_list.csv` is a parameter list whose every row is a card of that deck.

`secondary_param_file` raises `NotImplementedError` — there is no second calibrated surface yet.

**The cases of a round are written by `python scripts/materialize_adapter_ensemble.py [--baseline]`** (site config sourced), the driver every adapter model shares: one matrix row to `write_parameter_file`, then `create_case`. Run it with `--dry-run` first.

## Step 3 — validate before submitting

```bash
python scripts/validate_pflotran_ensemble.py --expect-baseline
```

`scripts/validate_pflotran_ensemble.py` is PFLOTRAN's validator. It reads the input files a case needs from the base deck (the mesh, the side sets, the restart checkpoint, the forcing, the database), prints them, and requires each in every case directory; its "nothing else was written" check is a line diff of each case's deck against the base. `scripts/validate_ecosim_ensemble.py` is EcoSIM's and cannot parse a PFLOTRAN parameter id. `scripts/validate_model_ensemble.py --expect-baseline` is the shared check of sampled values and of the baseline case, through the backend.

**Always materialize a `--baseline` case.** A round whose V0 exists only as a matrix row cannot answer "does the base still reproduce?", and that gate went unevaluable for a whole cycle on another model for exactly this reason.

## Step 4 — submit and monitor

`submit_ensemble` sbatches each case's `submit.sh`, writes `job_id.txt` beside it, and returns synthetic `DRYRUN-*` ids when `A2MC_DRY_RUN` is truthy **or `sbatch` is not on PATH** — so a dry run on a login node without SLURM looks identical to a real submission unless you check the ids.

Arm monitoring the moment anything is submitted, on **your own** launches only ([[feedback_monitor_only_own_session_launches]]) — follow `arm-hpc-monitoring`; do not re-derive a watcher shape.

**A two-case smoke run before an ensemble.** `python scripts/run_pflotran_smoke_ensemble.py --run-root <dir> [--run-length "<value> <unit>"] [--dry-run]` (the same through `scripts/run_smoke_ensemble.py --model pflotran`) writes one case with every parameter of the list at its lower bound and one with every parameter at its upper, through the materializer and `scripts/validate_model_ensemble.py`, and submits the two. It is the cheap test that the extreme decks start and write before a round is spent. `--run-length` rewrites the `FINAL_TIME` card in the deck each case runs; without it the run is full length. A deck that restarts from a checkpoint and keeps its clock resumes at the checkpoint's time, so give a final time after it; a deck whose `RESTART` block says `RESET_TO_TIME_ZERO` starts at zero. `--dry-run` stages and checks and submits nothing. **An agent stages with `--dry-run`, archives each case's `submit.sh` and deck in the stem's `submit_scripts/`, and submits each case with `tools/submit_run.py`**, so the two runs are in the case's run ledger; the script's own submission goes through the backend, which the ledger does not see.

**Rank count is an ensemble-design decision, and it perturbs the solve.** A parallel solve is not bit-identical to a serial one, so run the base case at the rank count you plan to use and compare it with the reference run before choosing; the rank count the reference was made at is the comparable one. A small serial run is also the cheaper ensemble shape when it fits: size it from the run's memory and wall time, and many members pack onto one node where a parallel run takes a node each. Set `A2MC_HPC_MPI_RANKS` **unconditionally** in the site config — a `${VAR:-N}` fallback there would never fire, since the machine config already set it ([[feedback_layered_config_override_must_be_unconditional]]).

## Step 5 — status, and what "done" actually means

`check_case_status` returns `PENDING` | `RUNNING` | `COMPLETED` | `FAILED`, keyed on the case's `.out` file and **`PFLOTRAN_EXIT_FAILURE = 88`**.

**A scheduler-COMPLETED case is not a usable case.** Census the outputs before trusting anything: `extract_history_variables` raises `FileNotFoundError` if no `*-mas.dat` is under the case path, and a truncated `-mas.dat` is a smaller sample only if the run ended for a benign reason — early termination is usually instability, so the surviving tail is biased.

**Cases still to run:** `python scripts/pflotran_worklist.py --run-root "$A2MC_OUTPUT_DIR" --prefix <case name prefix> --t-final <the deck's final time in hours>` lists every case whose mass-balance tape does not reach the final time. Give both options: their defaults are one case's.

## Step 6 — score against the target's own reduce

`parse_outputs` inventories a `*-mas.dat` **header** — "there is no output CDL for this model." Outputs are mass-balance columns plus Tecplot snapshots; there is **no NetCDF history tape**, so nothing here resembles the FATES or EcoSIM extraction path.

Three traps that have already changed a result:

1. **The measured clock is not the model clock.** A deck that spins up before its experiment starts runs ahead of the observations, so measured hour 0 is a later MODEL hour: the deck's experiment start. Every `window` is in MODEL hours, and a window written on the measured clock scores the spin-up, contains no observations, and still returns plausible-looking ratios. Find the experiment start from the deck and the team's own record of the experiment, declare it on each target that reads a measured series (`experiment_start_h`, which the reduce adds to that series' times), and apply it **once**: a window already in model hours gets nothing added, and a measured series file stays on its own clock. Do not leave it to the backend's default, which is the example deck's value, not your case's.
2. **An aggregate score can hide a large per-target error.** A change can leave the mean `|1 − ratio|` almost unmoved while one species flips from over- to under-predicted by a factor of two, which is how such an error survives review. **Report every target beside the aggregate.**
3. **A V0 gate licenses only what it tested.** A pass on time-mean targets, on the base case, with one build, licenses exactly that: not point-wise or peak-timing scoring, not another case, and not a rebuild on a new Cray PE, which re-runs the gate rather than inheriting it (`models/pflotran/BUILD.md` records the current build's re-run).

**For one case's score from the command line:** `python tools/pflotran_evaluate_case.py <case_dir> --targets "$A2MC_VALIDATION_TARGETS"` prints every target's observed and simulated value and their ratio beside the aggregate. **For each case's concentration series, which a trajectory surrogate needs:** `scripts/extract_pflotran_trajectories.py --run-root <dir> --first N --last M --out <npz>`; give it the case's own `--case-pattern`, `--targets` and `--n-steps`, since its defaults and its species table are one case's.

## Step 7 — the Phase-6 figure this model owns

`phase6-refinement` step 1b requires a sim-vs-obs overlay **covering every scored target** before the verdict is written, and routes the implementation to each model family. For PFLOTRAN that is here.

The figure must carry: **one panel per scored target**, not just the one the experiment aimed at; the **measurements as measured**, with gaps left as gaps; the **control drawn on top** so the V0 gate is visually confirmed rather than asserted; and the **whole trajectory**, not the windowed number alone.

Score through the target's own `reduce` (`outflow_concentration`, `outflow_flux`) rather than a reimplementation, or the figure and the round's score disagree for a reason no reader can see. Copy the case's template from `use_cases/{Model}_{Case}/scripts/` and adapt it — in a case built from `PFLOTRAN_template` that is `plot_sim_vs_obs_all_targets.py`, which draws through those two reduces and refuses to plot a curve that does not reproduce the score. The adapted script is **canonical in `phase_results/{stem}/`**, beside its caption and data.

## Model source, if it comes to that

The PFLOTRAN source and docs are **separate Bitbucket repos**; the GitHub mirror is dead. The private mirror is the `fork` remote and `origin` push is **disabled** — push model source to `fork`, never upstream ([[reference_pflotran_repos_and_clones]]). PFLOTRAN builds into a **shared CMake tree**, so `model-evolution` step 3.5 applies in full: archive the binary *before* building the change, record it with `tools/binary_archive_manifest.py --generate`, and bind runs to the archive rather than the live path.

`petsc-3.24` has been **tested and fails** on our pin, so a retired Cray PE is met by rebuilding PETSc 3.21.4 on a current one, not by moving to a newer PETSc. `cpe/23.12` was retired in 2026-09 and the current build is on `cpe/25.09`; getting and building it is `models/pflotran/BUILD.md`.

## Footguns, collected

- Sourcing `a2mc_config.sh` instead of letting the site config chain the non-CIME one.
- Treating `create_case` as "copy a template deck" — it stages the already-perturbed deck into `A2MC_OUTPUT_DIR/<case>` and assembles the case around it.
- Forgetting the database, mesh or restart files beside the deck.
- Reading `DRYRUN-*` job ids as a real submission, or a missing `sbatch` as a failure.
- Writing a window on the measured clock instead of the model clock, adding the experiment start twice, or leaving it to the backend's default.
- Reporting only the aggregate, which can barely move while one target inverts.
- Reading the V0 pass as licensing point-wise or peak-timing scoring.
- Assuming a card name from the docs when the source spells it differently.

## Related skills

- `phase0-design` (round opening), `phase5-testing` (the phase router), `phase6-refinement` (step 1b routes its figure requirement here), `restart-adapter-ensemble` (recovering a failed set), `arm-hpc-monitoring`, `calibration-discipline`, `plotting`, `model-evolution`, `onboard-model`.
- Siblings that do **not** transfer: `ecosim-run-workflow` (namelist-driven), `offline-testing-workflow` (CIME/FATES).

## Notes

- **Branch fit:** `adapter-kit` and any branch carrying the PFLOTRAN adapter. Model-specific by design ([[feedback_per_model_scripts_not_generic]]): the machinery it drives is generic, the traps are not.

