---
name: dvmdostem-run-workflow
description: Run and test DVM-DOS-TEM — the counterpart of ecosim-run-workflow, pflotran-run-workflow, and ats-run-workflow, for a model whose parameter set is a FOLDER of text files read by position and whose run needs a workspace (the developers' word for a run's working directory). Make the base workspace, check a parameter list, stage and validate cases, run the two-corner smoke run, submit, monitor, score against the per-variable output files and read the trajectories. Use for "run a DVM-DOS-TEM (TEM) experiment/probe/ensemble", "set up TEM cases", "submit the TEM runs", "why did my TEM case fail", "score the TEM run", or any DVM-DOS-TEM Phase-0/Phase-5 work. Encodes the model's traps — a block read by position, yearly values that cycle so that drift is measured on the scored mean, a wall clock that varies between parameter sets, and targets that the initial state already meets.
visibility: public
category: calibration
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [dvmdostem]
  summary: "DVM-DOS-TEM's Phase-0/Phase-5 procedure — a base workspace, a folder of positional parameter files, one NetCDF file per output variable, and run_status.nc as the verdict."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_dvmdostem_seed_citations.py   # run by scripts/build_dvmdostem_rag.py before it builds
    when: build
    blocks: true
---

# dvmdostem-run-workflow — run and test DVM-DOS-TEM

The DVM-DOS-TEM counterpart of `ecosim-run-workflow`, `pflotran-run-workflow` and `ats-run-workflow`. DVM-DOS-TEM (the Dynamic Vegetation, Dynamic Organic Soil, Terrestrial Ecosystem Model, often "TEM") is C++ and differs from its siblings in four ways that shape every step:

| | DVM-DOS-TEM | what follows |
|---|---|---|
| parameter set | a FOLDER, `parameters/`, of eight `cmt_*.txt` files, each holding one block per community type (CMT) | the "base parameter file" is a folder; a case perturbs a copy of it |
| how a value is read | by POSITION: the k-th data line of a block is the k-th variable the reader assigns. The label in a line's comment is never checked | never add, drop or reorder a line; write a value by editing its tokens in place (the adapter's writer does) |
| a run | happens in a WORKSPACE, a directory holding `config/`, `parameters/` and `run-mask.nc`, made by the model's own tools | each case is a copy of one BASE workspace |
| output | one NetCDF file per variable, time step and stage: `output/<NAME>_<yearly\|monthly\|daily>_<stage>.nc`, written only for the variables the case's `config/output_spec.csv` switches on | a target names its `tape`, for example `yearly_eq` |

**How far this is proven.** Single cases and one full ensemble have run this path through Step 6: case assembly, the run template, the node-packed launcher, the model's own status file and the worklist. Two cases' first rounds then ran Phases 1 to 6 with Step 7's tools and Step 8's scripts, one scored on the equilibrium stage and one on a dated record of the transient stage; what has not run is listed under Notes.

The model's knowledge base is profile `dvmdostem-<commit>` (`docs/dvmdostem-knowledge-base/README.md`); query it with `query-knowledge-base` before reasoning about a parameter or an output. How the model is built: `models/dvmdostem/BUILD.md`.

## Step 0 — source the case's site config

```bash
source use_cases/DVM-DOS-TEM_<Case>/config/dvmdostem_<case>_config.sh    # loads a2mc_noncime_config.sh itself
```

> **If an AGENT is running this, join the `source` to the command that needs it** — `source … && <command>`. A harness gives each shell call a fresh process, so a config sourced on its own is gone by the next call.

The settings this model adds, all in the site config: `A2MC_DVMDOSTEM_CMT` (the community type every run forces with `--force-cmt`), `A2MC_DVMDOSTEM_RUN_ARGS` (the years of the five stages and the log level: this is the run length), `A2MC_DVMDOSTEM_BASE_DIR` (the base workspace) and `A2MC_DVMDOSTEM_BINARY` (the archived binary). `A2MC_BASE_PARAM_FILE` is the base workspace's `parameters/` folder.

## Step 1 — the base workspace, made once per case

"Workspace" is the developers' word for the directory a run happens in, and it is used here in their sense. Their recipe makes one in five steps, written for their container, where workspaces live under `/data/workflows/` and the binary is `/work/dvmdostem`:

| | the developers' step | here |
|---|---|---|
| 1 | `pyddt-swd --input-data-path <dataset> /data/workflows/<name>`: set up a workspace | the same tool, into the case's BASE workspace, `$A2MC_DVMDOSTEM_BASE_DIR` |
| 2 | edit the workspace's config: switch on equilibrium-stage output (`IO` → `output_nc_eq = 1`) | `pyddt-config --set IO.output_nc_eq 1 config/config.js` |
| 3 | `pyddt-runmask --reset --yx 0 0 <workspace>/run-mask.nc`: all but one pixel off | the same, with the case's pixel |
| 4 | `pyddt-outspec --enable-cal-vars <workspace>/config/output_spec.csv`: the output variables | the same |
| 5 | `cd <workspace> && /work/dvmdostem -p 100 -e 1000 -s 0 -t 0 -n 0 -l monitor --force-cmt <N>`: run | not run in the base: the backend copies the base into one workspace per case and writes this line into the case's `submit.sh`, with the archived binary, `$A2MC_DVMDOSTEM_RUN_ARGS` and `--force-cmt $A2MC_DVMDOSTEM_CMT` (Step 4) |

Where things are on a machine without the container: there is no `/data/workflows/`. A case's workspaces live under its output root (the site config's `A2MC_OUTPUT_DIR` and its parent): the base workspace beside the run roots, and each run's workspace at `<run root>/<case name>/`. The binary is the archived one, `$A2MC_DVMDOSTEM_BINARY`.

Steps 1 to 4 are a script in the case's template:

```bash
source <site config> && bash use_cases/DVM-DOS-TEM_<Case>/case_template/make_base_dir.sh <ENV> <DATASET> <ROW> <COLUMN>
```

**A site with no dataset of the developers' builds its own** with `use_cases/DVM-DOS-TEM_template/scripts/build_inputs_from_datm_forcing.py` (a case has its copy in `scripts/`): monthly climate reduced from an E3SM DATM sub-daily forcing product at the site's cell (GSWP3-W5E5 is the one entry of its product table), CO2 cut to the climate's years from a dataset of the developers', and one value each for soil texture, topography, drainage class and vegetation class, with no fire. It writes the folder `pyddt-swd` reads as DATASET, refuses a month whose step count is not that of a 365-day year, and records what it read in `dataset_summary.json`. The projected files it writes are placeholders for a case with no scenario stage, said so in each file; the model reads them only at the start of that stage.

`pyddt-swd` copies the checkout's `parameters/` and `config/` and writes the dataset's paths into `config/config.js`. The script also sets `calibration-IO.caldata_tree_loc`, which the recipe does not; only the model's deprecated calibration mode (`--cal-mode`) uses that key, and no run made here passes the flag, so the line has no effect and a base workspace made by hand can leave the key as shipped. The script refuses to write over an existing base workspace.

Then read three things in the result, because every run inherits them:

- **`config/config.js`**: which CO2 and fire files `pyddt-swd` picked when the dataset holds several, and the `stage_settings` (`nfeed`, the nitrogen feedback, and `dsl`, the dynamic soil layers, are off in the pre-run and on afterwards as shipped).
- **`pyddt-outspec -s config/output_spec.csv`**: each scored variable must be on, at the target's time step, by the axes the target uses (plant type, compartment).
- **The community type is NOT in the base workspace.** It is the `--force-cmt` argument of each run. The dataset's own vegetation class is overridden.

## Step 2 — targets

A target names `variable` (a Name of `config/output_spec.csv`), `tape` (`<time step>_<stage>`, required, no default), and optionally `pft` (1 to 10; the model's PFT0 to PFT9; omit to sum) or `pfts` (a list of them, summed; the key EcoSIM's targets use for the same thing), `compartment` (`leaf`, `stem`, `root`; omit to sum) and `window` with `reduce`, or `time`. Template: `use_cases/TEMPLATE/validation/dvmdostem_template_targets.yaml`.

- **The developers' own targets** are in the model repository, `pyddt/src/pyddt/calibration/calibration_targets.py`, one entry per community type. The script `make_targets_from_model_file.py` in a case's `scripts/` folder (it comes with the model's case template) converts an entry into `targets.yaml`. The file gives no uncertainty or citation, and it has no entry for some community types whose parameters exist: check before choosing a community type.
- Validate: `python tools/validate_model_targets.py --model dvmdostem --targets <targets.yaml>`.
- **Check whether the initial state already meets a target.** The `initvegc` and `initvegn` lines of `cmt_bgcvegetation.txt` set the starting vegetation pools, and in the shipped files they equal the developers' targets. A slow pool (stems, coarse roots) moves little from its start over an equilibrium stage of the usual length, so its target is met by construction and says little about the parameters. Compare the two files before deciding which targets to score.

## Step 3 — the parameter list

One row per value: `name` is the label as written in the file (`cmax`, `cfall(0)`, `krb(2)`), `pft` the plant-type column 1 to 10, blank for a value that belongs to the whole community type.

```bash
source <site config> && python scripts/model_generate_bounds.py --model dvmdostem --frac 0.5 --out <draft.csv>   # every curated parameter, from the case's base files
source <site config> && python <stem>/prune_param_list.py <draft.csv> $A2MC_PARAM_LIST_FILE --case <Model>_<Case> --round <R> \
    --cmt-label "<n> (<name>)" --keep cmax,nmax,cfall(0),krb(0)     # a copy of use_cases/DVM-DOS-TEM_template/scripts/prune_param_list.py
source <site config> && python tools/check_param_list_against_base.py                                            # rows resolve, baselines inside bounds, write-back exact
source <site config> && python tools/check_dvmdostem_tested_params_in_kb.py --param-list $A2MC_PARAM_LIST_FILE --targets $A2MC_VALIDATION_TARGETS
```

What the model imposes on a list:

- **`krb` sits inside an exponential** (`kr = exp(kra·vegc + krb)`), so bound it additively, never as a percentage: it is an exponent, so the same percentage changes the rate by a factor that depends on how large the value is.
- **`cpart` cannot be sampled alone.** The three allocation fractions of a plant type must sum to one and agree with the `initvegc` shares to 0.1 percent, or the run stops at start-up.
- **Some lines of a community type are read and never used.** The curated seed marks each `inert` and the wiki's `02_parameters/index.md` lists them with the evidence. Leave them out of a list.
- **Nitrogen parameters act only where `nfeed` is on.** The developers calibrate `cmax` against `INGPP` with it off, in a separate run.
- **A compartment a plant type does not have is zero in the file and gets no row.**
- The developers' staged order, when a round follows it: `cmax` against `INGPP`; `nmax` and `micbnup` against GPP and available nitrogen; `krb` against NPP; `cfall` against vegetation carbon; `nfall` against vegetation nitrogen; `kdc*` against soil carbon (wiki `10_restart_and_calibration/developers_calibration_procedure.md`).

## Step 4 — stage and validate

```bash
source <site config> && python scripts/materialize_adapter_ensemble.py --baseline      # one case folder per matrix row, plus the baseline as case 0
source <site config> && python scripts/validate_dvmdostem_ensemble.py --expect-baseline --targets-file $A2MC_VALIDATION_TARGETS
```

A case folder is that case's workspace: `config/` (copied from the base workspace, its paths made the case's own), `parameters/` (the perturbed copy), `run-mask.nc` and `submit.sh`. The model writes `output/` there and **deletes it at the start of every run**.

`scripts/validate_dvmdostem_ensemble.py` reads every case back: each sampled value is the design's, nothing else changed in any community type, no line was added or lost, the input files exist, the run script names the configured binary, arguments and community type, and every output a target reads is switched on. Use it, not `scripts/validate_model_ensemble.py`, which expects one parameter file per case.

## Step 5 — the smoke run, before any round

```bash
source <site config> && python scripts/run_smoke_ensemble.py --model dvmdostem --run-root <new folder> --dry-run
```

This runs `scripts/run_dvmdostem_smoke_ensemble.py`: two cases, every listed parameter at its lower bound and every one at its upper, staged and validated, nothing submitted. Add the baseline to the same folder (`materialize_adapter_ensemble.py --baseline` with the smoke matrix). The runs are full length; this model has no shortened smoke run.

Submit each case through the run ledger, after copying its `submit.sh` into the log's `phase_results/{stem}/submit_scripts/`:

```bash
python tools/submit_run.py --case-dir use_cases/DVM-DOS-TEM_<Case> --round <R> --cycle 0 --case <name> --stem <stem> \
    --purpose "..." --differences "the base EXCEPT ..." --binary $A2MC_DVMDOSTEM_BINARY \
    --run-dir <case folder> --job-id-file <case folder>/job_id.txt -- <case folder>/submit.sh
```

Watch with `tools/model_ensemble_status.py --model dvmdostem --run-root <folder> --case-prefix <prefix> --watch 60 --state-file <stem>/watch_state.json --on-end '<the settle command submit_run.py printed>'`, under `arm-hpc-monitoring`.

**What to read from the smoke run, to plan with:**

- **Wall clock varies severalfold between parameter sets of the same run length**, and the baseline is not necessarily the fast one. A time measured on a login node is not the time on a compute node. Set `A2MC_HPC_WALLTIME` from the slowest of the smoke cases with headroom; a case killed by the wall clock leaves no `run_status.nc` and looks like a model failure until its scheduler record is read.
- **Memory is small** for a one-pixel run, so many cases fit on one node.
- **A corner that crashes is a finding about the bounds.** Narrow the bound or record the limit before sampling.

## Step 6 — the round

`phase0-design` drives it: sample with `scripts/create_adapter_parameter_sample.py`, stage and validate as in Step 4, submit, monitor. Each case is one serial job, so the queue ceiling counts one job per case.

- **Measure the partition before choosing how to submit**: `tools/check_partition_health.sh --capacity <partition> <n cases>`. One job per case goes to the shared partition; when that is contended, pack a node.
- **The node-packed launcher** is `case_template/submit_ensemble_packed.sh` of the case (it comes with the model's case template; set the lines marked `<<< SET`, and pass the allocation's log paths under the run root at submission, as its usage says, since the directives are relative and never discard a log). One node-exclusive allocation runs as many cases at once as the node has cores, each worker taking the next case of a worklist and running that case's own validated `submit.sh`, so the launcher restates nothing about the run. A case is claimed once (an atomic `mkdir` under `<run root>/.claims`) and never reclaimed, because a second run would delete the first one's output. Submit it as an array whose size is the number of nodes; every node reads the same worklist.
- **Gate it on one node first.** A case runs slower when a node's worth of them run and write at once. Run one node on a short worklist that includes the baseline, read the per-case times the launcher prints, set the cap on one case (`A2MC_PACKED_CASE_TIMEOUT_S`) and the reserve (`A2MC_PACKED_RESERVE_S`) from the slowest, and compare the baseline's output files with a baseline run alone: they must be the same apart from the wall-clock time the model records in `run_status.nc`.
- **Watch a packed submission with the job number**: `tools/model_ensemble_status.py ... --ensemble-jobs <job id>`, or a case that dies inside the allocation reads as running.

- **What is left to run**: `python scripts/dvmdostem_worklist.py --run-root <root> --prefix <case prefix> --tape yearly_eq --years <equilibrium years> --reasons`. It lists a case that never started, was interrupted, failed, exited 0 while the model reports the pixel failed, or whose tape is short.
- **A case's verdict is the model's**: `output/run_status.nc` reads 100 for a pixel that ran to the end, -100 for a failure, -5 for a timeout, 0 for a masked pixel. The executable exits 0 even when pixels fail.

## Step 7 — score and read

```bash
python tools/dvmdostem_evaluate_case.py --targets <targets.yaml> <case folder>                # one case, target by target
python scripts/extract_dvmdostem_trajectories.py --run-root <root> --case-pattern '<prefix>{N}' \
    --first 0 --last <N> --targets-file <targets.yaml> --out <file.npz>                       # every case's series behind each score
```

Phase 1 and Phase 2 use the shared tools through the backend (`phase1-exploration`, `phase2-screening`). The trajectory file is what a sim-against-target figure of a whole ensemble is drawn from; figures follow `plotting`.

**The sim-against-target figure for a handful of runs** (a baseline and its corners, a base and its variants) is `use_cases/DVM-DOS-TEM_template/scripts/plot_sim_vs_obs_timeseries.py` (a case has its copy in `scripts/`; copy that into the phase's results folder): one row per scored target, its whole tape and a zoom on the scored record, with the observation, its uncertainty and the tolerance as a box at the scored record. Its series are the backend's own selection and its values `reduce_target`'s, the scorer's function, so the figure and the score cannot disagree; `--stage-start` dates a transient or scenario tape, `--control` names the run drawn black dashed, `--log` puts a target on a log axis, and `--obs-sd` draws each observation's standard deviation from a table of the observations.

**The whole-ensemble figure** is `plot_ensemble_vs_targets.py`, beside it in the template: every case's series from the trajectory file, the zoom on the scored record, and the spread of all cases' scored values, with the lowest-cost and most-in-band cases marked. `--cases FILE` draws a screening's leading cases as the same figure.

- **Read the trajectories before trusting a score, and measure drift on the scored mean, never on single years.** A target on the equilibrium stage is usually the mean of its last years; one on the transient stage is a dated record or window, scored on that year's climate. Under the equilibrium stage's constant climate the yearly values can still repeat in a short cycle whose period depends on the parameters, so two single years a century apart can differ by several percent with no drift at all. Compute the drift with the targets' own window, at the baseline and at the corners of the parameter list, since the approach to equilibrium differs between them.
- **A scoring window that is a whole number of cycles removes the cycle from the score.** Measure the cycle's period in the smoke cases before fixing the window.
- **Slow pools settle last.** Whether they need a longer equilibrium stage, a criterion on drift, or to be left unscored is a design decision for the round, not a detail.
- **Fluxes respond to the calibration parameters far more than slow stocks do** over a run of this length.

**Reading the round's own steps (Phases 2 to 4)**, three more scripts of the template, each run on a copy in the phase's results folder:

- **`screening_patterns.py`** reads a screen's ranked table: how the targets' errors move together across the cases, how many cases meet each pair of targets, the leading cases grouped by the targets they miss and, with the design and its problem file, each parameter's separation of the leaders from the rest.
- **`morris_step_effects.py`** finds every Morris step of a named parameter, a pair of consecutive cases differing in that parameter alone, and reports its effect on each named target, as an elasticity for a positive parameter and per unit for an exponent such as `krb`; it can project a target after a set of moves by those effects.
- **`lever_steps_by_context.py`** lists one parameter's steps on one target with the values of other parameters at each step, and the rank correlation of the effect with each: whether a lever's strength depends on where in the design it is moved.

## Step 8 — an experiment cycle's variants (Phases 5 and 6)

These scripts come with the model's case template in `scripts/`. Copy each into the phase's results folder and run it there (`add-tool`, the template tier); each that draws or counts a tolerance reads it from the targets file's `cost_config.tolerance` unless `--tolerance` is given.

- **`stage_variants_from_base.py`** (Phase 5) stages each variant of a design file as a copy of one base case's workspace, writes the values with the adapter's writer, and reads everything back: every designed value is in its file, nothing else changed in any community type, the control is byte-identical to its base. It exits non-zero on any departure and writes a staging record and a worklist; nothing is submitted.
- **`score_variants_against_base.py`** (Phase 5) scores the completed variants against every target, checks the control against its base case's row, and reads extra yearly outputs, writing the tables and the one figure the testing log rules on.
- **`refine_variants_against_ensemble.py`** (Phase 6) draws every scored target's series for each variant, the target a box at its scored record, and every run the round has tested against the round's ensemble: whether any beats the ensemble's lowest cost, and whether any reaches ground no ensemble case does. A cycle with several bases passes one scored file per base (`--variants-y`) and one control per base (`--control V0,V6`); `--design` with `--colour-by` colours each variant by one parameter's value on the `plotting` skill's ramp. It refuses to draw unless each series, reduced by the scorer's own reduction, reproduces the scored value.
- **`rank_arms_by_declared_cost.py`** (Phase 6) ranks the arms by targets in band and then by the declared cost, beside each arm's moves, one plant type's pools at the scored record and its nitrogen limitation, from the tables of the next two scripts.

**Tracing a mechanism to the plant type and flux that carry it (Phases 3 and 6):**

- **`trace_allocation_by_plant_type.py`** splits each arm's scored pools by plant type and compartment, with each type's production over the scored year, and checks that the types a target names sum to its scored value.
- **`gpp_against_ingpp_by_arm.py`** sets one plant type's GPP against its GPP without nitrogen limitation, and its NPP likewise, over the scored year: whether an arm's low production is nitrogen limitation. Each flux is read from the tape the run's own `config/output_spec.csv` writes it on.
- **`compartment_seasonal_budget.py`** reads one plant type's compartment month by month: in a month with no GPP the pool pays its own maintenance respiration, which the script checks against the model's temperature factor, and it can project the compartment's response to a raised `krb`. **`compartment_budget_by_branch.py`** splits the same months by the allocation branch the model took, from the sign of the type's NPP: whether a change reaches the compartment through its own respiration or through the remainder stem and root share.

## The knowledge base, when the model or the seed changes

| step | tool |
|---|---|
| the output registry from the model's `config/output_spec.csv` | `scripts/extract_dvmdostem_outputs.py` |
| the wiki against the source: files, lines and routines, then the model's own names (parameter labels, output variables, options) | `tools/validate_wiki_vs_source.py --model dvmdostem`, then `tools/validate_dvmdostem_wiki.py` |
| the wiki carried to another commit | `scripts/repin_dvmdostem_wiki.py` |
| the curated seed's citations, and that each parameter's reader line is the line that reads it | `tools/check_dvmdostem_seed_citations.py` |
| the index and the graph | `scripts/build_dvmdostem_rag.py` (`rebuild-rag`) |
| the adapter's offline chain on synthetic files, no binary | `tests/test_dvmdostem_e2e.py` |

## Model source, if it comes to that

`model-evolution`. The checkout's `origin` push is disabled and `fork` is the user's fork; push model source to the fork only.

## Footguns, collected

- **Editing a parameter file by hand and shifting a line.** The model reads the wrong variables without an error. Use the adapter's writer, then the validator.
- **Forgetting that `output/` is deleted at the start of a run.** A rerun in a case folder destroys the previous result; rerun in a new folder when the old result matters.
- **A leftover Monthly entry in `output_spec.csv`** turns a yearly target's file into a monthly one: the finest requested time step wins.
- **Reading a scheduler COMPLETED as success.** Read `run_status.nc`, which the worklist and the status tool do.
- **The binary carries its library path** (it is linked with `-rpath`), so a job loads no modules. A rebuilt environment at another path breaks an archived binary; keep the environment the binary was built in.

## Related skills

`onboard-case` (a new case) · `phase0-design` to `phase6-refinement` · `arm-hpc-monitoring` · `restart-adapter-ensemble` · `query-knowledge-base` · `rebuild-rag` · `plotting` · `calibration-log`

## Notes

- **Branch fit:** the non-CIME line. DVM-DOS-TEM is an adapter model under `models/dvmdostem/`.
- **What has run, and what has not:** Phases 0 to 6 have run on two cases of one pixel each, one at the equilibrium stage and one through a spin-up and the transient stage. Not yet: a job array of one case per task (the template has no such launcher), a multi-pixel run, and the scenario stage.

