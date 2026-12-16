---
name: ats-run-workflow
description: Run and test ATS — the XML-deck counterpart to ecosim-run-workflow. Design a probe or ensemble, write perturbed Teuchos ParameterList decks, assemble case directories, submit, and score against the deck's own observation files. Use for "run an ATS experiment/probe/ensemble", "set up ATS cases", "submit the ATS array", "why did my ATS cases fail", "score the ATS run", or any ATS Phase-0/Phase-5 work. States plainly which half of the adapter is complete and which is v0.1, because a first ATS case is onboarding the run path as well as the case.
visibility: public
category: calibration
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [ats]
  summary: "ATS's Phase-0/Phase-5 procedure — a nested XML deck as the parameter file, observations declared in the deck, and a run path that is honestly v0.1."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_ats_tested_params_in_kb.py   # check 44: a staged parameter list's parameters are in the knowledge base
    when: commit
    blocks: false
    args: --only S1,G1,G2,G3,K1,W1
---

# ats-run-workflow — run and test ATS

The ATS counterpart to `ecosim-run-workflow`. ATS is structurally unlike both siblings: it is **C++**, its parameters live in a **nested Teuchos ParameterList XML deck addressed by path**, and its calibration targets come from the deck's **`observations` block** rather than from a history tape.

## ⚠ Read this before planning a campaign

`models/ats/backend.py` states its own status, and this skill repeats it rather than papering over it:

> * `parse_parameters` / `parse_outputs` / `write_parameter_file` — **COMPLETE** (XML in/out).
> * `create_case` / `submit_ensemble` / `check_case_status` / `extract_history_variables` — **functional-minimal**: they encode the real ATS run shape (stage deck, `srun ats`, completion markers, observation-file extraction) but the run-template and observation-injection polish is deferred.

**Proven on one case.** A first real case's test run went through this path end to end, `create_case`, the run template, the completion marker and the observation-file extraction, and matched its paper's published discharge scores (KGE and rescaled KGE at the paper's precision, NSE one rounding step lower); `models/ats/BUILD.md` records it on its proving-run line. It needed fixes on the way, now in the code (observation files found by their first line, the discharge alignment). Observation injection was not exercised, because that case's deck declares its own observations. The template case, `use_cases/ATS_template/`, carries a `<PLACEHOLDER>` for every site value and a null on every observation, on purpose.

So a new case still (a) runs a **single case end to end before designing an ensemble**, and (b) logs what breaks, because the next person inherits it. The ensemble, Phase 5 and Phase 6 halves of this skill have not yet run on a real case.

## Step 0 — source the RIGHT configs

```bash
source use_cases/ATS_<Case>/config/ats_<case>_config.sh    # auto-sources a2mc_noncime_config.sh
```

> **If an AGENT is running this, join the `source` to the command that needs it** — `source … && <command>`. A harness gives each shell call a fresh process, so a config sourced on its own is gone by the next call, and the script then reports its variables unset as though nothing had been sourced. A human at a terminal is unaffected. Full statement: `AGENTS.md` §"Source the config and run in the SAME command".


**`a2mc_config.sh` is the CIME/FATES one and is the wrong file here** ([[feedback_two_machine_configs_cime_vs_noncime]]). The site config chains the right one and repairs a wrong choice, but cannot unset what a mistaken CIME config already exported.

## Step 1 — the parameter surface is the XML deck, addressed by PATH

A parameter is **not** a bare name. It is a leaf in a nested `ParameterList`, addressed by its path through the tree, and `ATSParameterParser` / `set_parameter_values` read and write it in place. The grouping axis is **`region`** — a *string* axis, so a tool that coerces the axis to an integer PFT id raises on this list.

**Every value in the shipped template is a `<PLACEHOLDER>` on purpose.** Filling one with a plausible-looking number is worse than leaving it, because a fabricated config looks like a working one ([[feedback_placeholder_targets_structure_not_values]]). The RED gate is the deliverable until the real values arrive.

**`bound_source` is required on every row** from the five-term vocabulary; for a model with no worked case, honest rows are `provisional:` and say why.

**Draft, then check the list with the shared tools.** `python scripts/model_generate_bounds.py --model ats` (site config sourced) writes one row per deck address of each seed parameter whose role is calibratable, with the deck's value as the row's `baseline` and provisional bounds around it. `python tools/check_param_list_against_base.py` then checks the agreed list against the deck (each address resolves, the baseline lies inside its bounds, a write returns the value written), and `python tools/check_ats_tested_params_in_kb.py --param-list "$A2MC_PARAM_LIST_FILE" --targets "$A2MC_VALIDATION_TARGETS"` checks that each sampled parameter is set by the knowledge base's example deck, is a graph node with a mechanism and a route to a scored output, has a cited seed entry and a wiki page, and that the seed's citations resolve at the profile's commit. The commit hook runs it on a staged list (advisory) and `tools/check_setup_ready.py` fails on it before Phase 0. `baseline` is the deck's value, where this case starts; `default` is the model's own value, for reference.

**A deck derived from another is derived by a recorded spec, and checked before a run is spent on it.** `python scripts/derive_ats_deck.py --deck SRC.xml --spec SPEC.yaml --out DST.xml [--report REPORT.json]` keeps one branch of the process tree and drops what the spec names, so the case's deck can be rebuilt from its source and the spec. `python tools/check_ats_deck.py DECK.xml [--registry CDL] [--hydrology-only]` checks the result: the process tree against the definitions it needs, that the input files exist, and the observations against the output registry.

## Step 2 — targets are declared IN the deck, not in a history flag

This is the difference that catches people coming from FATES or EcoSIM. There is no history tape and no `hist_fincl` analogue:

`create_case` stages the deck as given and **injects nothing** (`models/ats/backend.py`, `create_case`), so every scored target must already be an observation the deck declares. A run script rendered from the HPC run template (`models/ats/runtemplates/hpc_standalone.sh.tmpl`, named by the site config's `A2MC_ATS_RUNTEMPLATE`, from which it sets the shared `A2MC_MODEL_RUNTEMPLATE` the backend reads) marks a run complete only when every observation file the deck names was written; the plain local script `create_case` writes without a template checks only ATS's exit code.

Two consequences:

- **An observation is already reduced over its region by the deck's `functional`.** Reducing it again in the scoring path double-applies the reduction. Read what the deck's functional already did before choosing a `reduce`.
- **A target that is not in the deck produces no output at all** — not a NaN, not an empty column. If a target is missing after a run, check the deck's observations block before suspecting extraction.

Outputs are HDF5/XDMF visualization plus **delimited-text observation files**. The deck names each file (`observation output filename`, any suffix: `.dat` and `.csv` are both common) and sets its column delimiter (`delimiter`, default comma, and a deck may set another, such as a space), so never find them by suffix or read them as comma-separated. `extract_history_variables` recognises one by the first line ATS writes into it, `# Observation File:`.

## Step 3 — one case, end to end, before any ensemble

```bash
python scripts/materialize_adapter_ensemble.py --dry-run          # ALWAYS dry-run first
python scripts/materialize_adapter_ensemble.py --baseline --baseline-index 0
python scripts/validate_ats_ensemble.py --expect-baseline
```

`scripts/validate_ats_ensemble.py` is ATS's validator. For each case it reads the deck ATS runs, `<case>.xml`, and checks: every sampled value against the matrix; every other parameter against the base deck, in document order, so an edit made after the case was written is found wherever it is; that each input file the deck names exists (the mesh, the restart checkpoint, the forcing); the bounds; the baseline; and that `submit.sh` assigns this case's deck, directory and the configured binary. `scripts/validate_model_ensemble.py` is the value check shared by every model, and `scripts/validate_ecosim_ensemble.py` is EcoSIM's and cannot read an ATS deck. Validate before shortening a case: a case whose `end time` was changed fails the validator, by design.

**Always materialize a `--baseline`.** A round whose V0 exists only as a matrix row cannot answer "does the base still reproduce?".

Then run that single case and read its output before scaling. Given the v0.1 run wiring, the questions to answer first are mechanical: does the staged deck resolve its mesh path, does `srun ats` start, does the completion marker appear, and does each observation file the deck names exist, with the expected columns.

**Give that first run a generous time limit, then set the ensemble's from what it used.** Its cost is unknown until it has run, and only the time used is charged. A limit reasoned from a spin-up timed out one first run at day 1901 of 2190; the same six-year hydrology-only watershed run then took 2 h 17 min on 128 ranks of one node. ATS prints its own `wallclock duration` at the end of its standard output.

## Step 4 — submit and monitor

`create_case` writes a per-case run script, rendered from the run template when the site config names one and otherwise a plain local script, and `submit_ensemble` dispatches it. A single run, a test or a probe, is submitted with `tools/submit_run.py`, which registers it in the case's run ledger and prints the command that settles it; give that command to the watcher (`tools/watch_slurm_array.sh -X`), so the ledger records the model's verdict when the job ends. Arm monitoring the moment anything is submitted, on **your own** launches only ([[feedback_monitor_only_own_session_launches]]) — follow `arm-hpc-monitoring` rather than re-deriving a watcher.

**A two-case smoke run before an ensemble.** `python scripts/run_ats_smoke_ensemble.py --run-root <dir> [--run-length <value>] [--dry-run]` (the same through `scripts/run_smoke_ensemble.py --model ats`) writes one case with every parameter of the list at its lower bound and one with every parameter at its upper, through the materializer and `scripts/validate_model_ensemble.py`, and submits the two. It is the cheap test that the extreme decks start and write before a round is spent. `--run-length` rewrites the `end time` parameter, in the deck's own end time units, in the deck each case runs; without it the run is full length. The deck a case runs is `<case name>.xml`, not the copy under the base deck's name beside it. Observations after the new end time are not written, so a smoke run tests that the model starts and writes, not the score. An agent stages with `--dry-run`, archives each case's `submit.sh` and run deck in the stem's `submit_scripts/`, and submits each case with `tools/submit_run.py`, so the runs are in the case's run ledger. `--dry-run` stages and checks and submits nothing.

**Cases still to run:** `python scripts/ats_worklist.py --run-root "$A2MC_OUTPUT_DIR" --t-final <time>` lists every case that is not complete: no completion marker, a failure marker, no observation series, or a series that stops before `--t-final` (in the observation file's own time units). Without `--t-final` a series that stops short is not detected.

**Census before scoring.** A scheduler-COMPLETED case is not a usable case; check that each case actually produced every observation file its deck names, with the expected columns, and treat a partially covered window as an ERROR rather than a smaller sample — early termination is usually instability, so the surviving tail is biased.

**For one case's score from the command line:** `python tools/ats_evaluate_case.py <case_dir> --targets "$A2MC_VALIDATION_TARGETS"` prints each target's scored value and, for a discharge series, its NSE, KGE and rescaled KGE with the days they cover; a run that stops before the window's last measured day is refused, not scored. **For each case's daily series, which a trajectory surrogate or a look at when an ensemble goes wrong needs:** `python scripts/extract_ats_trajectories.py --first 1 --last N --out <npz>` (site config sourced) writes the simulated series of every series target on the measured days, from the backend's own alignment, and compares the first cases with the scorer before writing.

## Step 5 — the Phase-6 figure this model owns

`phase6-refinement` step 1b requires a sim-vs-obs overlay **covering every scored target** before the verdict is written, and routes the implementation here for ATS.

The figure must carry **one panel per scored target**, the **measurements as measured** with gaps left as gaps, the **control on top** so the V0 gate is visually confirmed rather than asserted, and the **whole trajectory** rather than the windowed number alone. Score through the target's own `reduce` — remembering the deck's `functional` has already reduced over the region — and copy the case's template from `use_cases/{Model}_{Case}/scripts/`, adapting it so the canonical script lives in `phase_results/{stem}/` beside its caption and data.

**Self-check before trusting it.** The windowed number the figure draws must reproduce what the scoring path reports. If it does not, the figure is drawing something other than what the round is scored on, and it should say so instead of plotting.

## Model source, if it comes to that

ATS builds into a **shared CMake tree**, so `model-evolution` step 3.5 applies in full: archive the binary *before* building a change, record it with `tools/binary_archive_manifest.py --generate --model ats`, and bind every run to the archive rather than the live build path — a queued job resolves its executable at run time, and the rebuild that swaps it need not be yours ([[feedback_bind_runs_to_archived_binaries]]). ATS is in the manifest's `ARCHIVES` registry; a case's round binary is recorded in its `config/calibration_rounds.yaml` under `model_change_ledger.round_binaries`, which `tools/submit_run.py` checks at submission.

**A shared-library build is not frozen by archiving its executable.** The archived `ats` still loads its libraries from the build root's `amanzi-install/` and `tpl-install/` (`ldd` lists them), so a rebuild in that root changes what the archived binary runs. Make both install trees read-only once the build is archived (`chmod -R a-w`), and build a change in a new root. `models/ats/BUILD.md` has the tested build.

Push model source to the `fork` remote only, never upstream ([[feedback_model_source_push_fork_only]]).

## Footguns, collected

- Sourcing `a2mc_config.sh` instead of letting the site config chain the non-CIME one.
- Expecting a history tape or a `hist_fincl` list — targets are observations **the deck declares**, and `create_case` adds none.
- Double-reducing an observation the deck's `functional` already reduced over its region.
- Filling a `<PLACEHOLDER>` with a plausible number so the config *looks* ready.
- Designing an ensemble before one case has run end to end, on a run path its own author calls v0.1.
- Treating a scheduler-COMPLETED case as a scored case.
- Coercing the `region` grouping axis to an integer.
- Finding observation files by a `.dat` suffix or splitting them on commas: the deck chooses both, and a `.dat` in the case directory can be a geochemistry database.
- A first run's time limit reasoned from a spin-up rather than set generously.
- Archiving a shared-library executable and then rebuilding in the same root, which changes the libraries it loads.

## Related skills

- `phase0-design` (round opening), `phase5-testing` (the phase router), `phase6-refinement` (step 1b routes its figure requirement here), `restart-adapter-ensemble` (recovering a failed set), `arm-hpc-monitoring`, `calibration-discipline`, `plotting`, `model-evolution`, `onboard-case`, `onboard-model`.
- Siblings that do **not** transfer: `ecosim-run-workflow` (namelist-driven), `pflotran-run-workflow` (card-deck driven), `offline-testing-workflow` (CIME/FATES).

## Notes

- **Branch fit:** `adapter-kit` and any branch carrying the ATS adapter. Model-specific by design ([[feedback_per_model_scripts_not_generic]]).
- **Status:** revised from the first real case's test run (`onboard-model` step 15). Its ensemble, Phase 5 and Phase 6 steps have not yet run on a real case; refine them from the first campaign that does, with `refine-skill`.

