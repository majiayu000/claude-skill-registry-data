---
name: build-surrogate
visibility: public
category: calibration
description: Build, score, interpret and hand over a learned surrogate of a process model from a finished calibration ensemble — data assembly, a capability audit, the S0/S1/S2/S3 tier ladder in `models/surrogate/` and its gated ascent, architecture comparison, constraints checked against the model's own output, the hold-out design that decides what the numbers MEAN, the attainability of the acceptance bar, attribution, and surrogate proposals verified by running the process model. Use when the user says "build a surrogate", "train an emulator", "can we emulate EcoSIM/PFLOTRAN", "fit a surrogate on the ensemble", "speed up the search with a surrogate", "build a KGML emulator", "compare emulator architectures", "which parameters does the emulator use", "why does the surrogate fail acceptance", "verify the surrogate's proposals", or asks whether a finished ensemble can support one. Covers both use modes — calibration accelerator (`offline_search`) and emulator (`online_inference`) — which gate on different criteria and are not interchangeable.
allowed-tools: [Read, Glob, Grep, Write, Edit, Bash]
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [calibration]
  summary: "Build a learned surrogate from a finished ensemble: data, capability audit, tier ladder, architectures, constraints, split design, attainable acceptance, attribution, model-verified proposals, packaging. Model-agnostic."
---

# build-surrogate — a learned surrogate, from a finished ensemble to a verified, handed-over artifact

A surrogate is a statistical model of **a process model**, fitted to an ensemble that model already produced. It is not an adapter and not a model: it is bound to one `(model version, parameter list, bounds, base parameter file, scoring convention)` tuple, exactly as a RAG profile is bound to a source commit, and it is invalid the moment any of those changes.

**Three questions are answered before any fitting:** what the surrogate is FOR (Step 0), what the ensemble can PROVE about it (Steps 1 and 4), and whether the bar it will be judged on is REACHABLE at all (Step 4). **One thing decides whether it worked, afterwards:** the process model, run on what the surrogate proposes or replaces (Step 11). No surrogate result stands on the surrogate's own word (`models/surrogate/README.md`, "The one rule").

```text
 0  use mode           what it is FOR -> which bar, which objective (no collapse rule by default)
 1  hold-out design    a Phase-0 decision: an independent lattice, drawn and RUN, then held
 2  assemble the data  inputs, outputs, trajectories, EVERY per-period driver; reduce-and-check
 3  audit capability   what the module can do for THIS case's outputs, before choosing arms
 4  support + reach    the gate (scored targets) and the ATTAINABILITY of the bar at this size
 5  ladder + learners  S0..S3, learner axis orthogonal, joint vs per-target, seed replicates
 6  architectures      one change at a time, controls, both protocols, converged fits
 7  constraints        verified against the model's OWN output before they are declared
 8  score              within-case and anomaly skill, withheld conditions, the consumer's objective
 9  interpret          weights, parameters, attribution against the model's own sensitivity
10  decide             name the mechanism (six of them), then attempt again or take one of five exits
11  propose + verify   preregister, re-stage a control, run the process model, measure regret
12  promote + package  the verdict is still BINDING; ship the report with the artifact
    the build loop     Steps 5-10 repeat as ATTEMPTS on a validation partition; the final test is read once
    throughout         prior art first; ledger + monitors; large arrays off home; stem folders
```

Every stage writes into the case's own `phase_results/{stem}/` with a free-form log beside it (`calibration-discipline`, `calibration-log`); figures follow `plotting`. A complete worked example of every stage on one case, with the logs each step produced, is listed under Cross-references.

---

## The build loop — how Steps 5 to 10 repeat, and how a build ends

**Steps 5 to 10 are not run once.** A build repeats them as **attempts**: one change, a falsification bar written before the fit, a measurement on the validation partition, and a decision (Step 10) that either starts the next attempt with a remedy or ends the build at a named exit. The design and the two builds it was drawn from are in `docs/49_Surrogate_Build_Loop_Plan.md`; both iterated by hand and read the same held-out data on every attempt, so by the end neither had a test it had not already inspected.

**Before the first attempt, declare four things.** None may change silently afterwards.

1. **The use mode and the scope** (Step 0). For `online_inference` the scope is either *new parameters under the training conditions* or *new conditions*, named (years beyond the record, another forcing record, another site). For `offline_search`, name the consumer's own objective beside the per-target bar.
2. **Three partitions, by case IDs and by periods.** **Training**, which the fits see. **Validation**, for checkpoint selection and every attempt's diagnosis, read as often as needed. **The final test**, read ONCE, after the artifact is frozen and its weights hashed, for the verdict; for a scope of new conditions it holds conditions in neither of the others.
   - **Partition by distinct conditions, not by calendar labels.** A forcing record can repeat a period under another label, and a withheld copy of a training period tests nothing new about the conditions. Correlate each period's drivers with every other's before withholding one, and keep a period in the same partition as every period that copies it.
   - **Anything already inspected is validation**, by this build or an earlier one. A final test that failed has now been read: it becomes validation, and another verdict needs a new final test.
3. **Every input, with its class and whether it exists where the emulator will run.** A parameter, a prescribed driver (weather, a management schedule) and a known initial state may all be inputs. An observation may be one only for an emulator declared as conditioned on it, which needs that observation wherever it runs. **A model-generated state (soil carbon, standing biomass) is never an input to the emulator that ships**: it is the process model's answer. It may be **predicted and carried** (`KGMLEmulator(carry_states=[...])`, rolled forward from a starting value passed as `carry_init`), or **supplied from the process model in a diagnostic attempt** (`carry_truth`), whose scores test a mechanism and are never an acceptance.
4. **Whether the case and the model have management or disturbance events** (Step 2).

The ledger's `open` also records the case's viability declaration (Step 0) and its hash; a case with no declaration file is recorded as the default, collapse rule none.

**Every attempt changes one thing** (Step 6), **writes its bar first** (Step 8), **is measured on validation only**, and **ends in Step 10's decision.** The exits:

| exit | when | what follows |
|---|---|---|
| 1 accepted | the bar is met on validation under the protocol of the declared scope: withheld conditions for new conditions, held-out cases for the training conditions | freeze, read the final test once; accepted only if it holds, then Step 12. If it fails, it becomes validation and the build continues or exits |
| 2 resolution-limited under the tested error model | the measured ranking and regret on the consumer's objective fail in every arm (Step 10), and the closed loop (Step 11) has been run or declined | record the recall, the regret and $s^*$; the bar is the PI's decision |
| 3 the limit is in the ensemble | the remedy is a condition or a state the ensemble does not vary or record | write what the next ensemble must vary or record, and why, as an open thread in the case's state aimed at the next round; `round-housekeeping` carries it into the open-questions list that round's Phase 0 reads |
| 4 attempt limit | `$A2MC_MAX_SURROGATE_ATTEMPTS` attempts (machine config), with none of the other exits reached | the verdict "not achieved after N attempts", with the last diagnosis and the mechanism still open, so a later build resumes from it |
| 5 scope narrowed | the emulator passes on a narrower scope than declared | re-declare the scope, then exit 1 on that scope's protocol, final test included; promotable for that use and nothing wider |

**Keep the build's record in its ledger**, one file per build at `use_cases/<Model>_<Case>/memory/surrogate_builds/<build_id>.json`, with an open thread in the round's state pointing at it:

```bash
python tools/surrogate_build_ledger.py open <ledger> --use-mode online_inference --scope "new conditions" \
    --training "..." --validation "..." --final-test-years <y0> <y1> --input "<name>:<class>:<source>" ... \
    --events management --bar "..."
python tools/surrogate_build_ledger.py attempt <ledger> --change "..." --bar "<written before the fit>" --stem <stem>
python tools/surrogate_build_ledger.py close-attempt <ledger> --diagnosis <stem>/diagnosis.json --mechanism "..." \
    --verdict failed --script ... --skill ... --defect ...
python tools/surrogate_build_ledger.py final-test <ledger> --artifact <frozen artifact>   # once
python tools/surrogate_build_ledger.py exit <ledger> --exit <1-5> --evidence "..." --script ... --skill ... --defect ...
python tools/surrogate_build_ledger.py next <ledger>                                      # what to do next
```

The ledger is saved after every command, so an interrupted build resumes from `next`. It refuses what this section forbids:
- a model-generated input outside a diagnostic attempt;
- an attempt past the limit;
- a close with no pre-set bar, no diagnosis or an unanswered question;
- a diagnosis not checked against the final test;
- a second final-test read;
- an exit its evidence does not support.

Exit 3 can write its hand-off into the round's state (`--state-round`). After a failed final test, `set-final-test` declares a new one.

**Close every attempt by answering three questions**, because they are how one build's findings reach the next instead of waiting for an audit. "None" is an answer, and is recorded.
- **Did it write a script another build will need?** A second use moves it into `models/surrogate/` or `scripts/` with a test.
- **Did it find a mechanism, signature or trap this skill does not name?** A `refine-skill` proposal.
- **Did it find a defect in the module or the tools?** A fix with a test that fails on the old code, or a `TODO.md` item tagged `(FRAMEWORK)`.

---

## Step 0 — resolve the USE MODE, because the two gate on different things

`use_mode` is a declared field on `SurrogateSpec` and it selects the acceptance battery (`MODE_CRITERIA` in `validate.py`). Choosing wrong does not produce an error; it produces a verdict about the wrong question.

| | `offline_search` — a calibration accelerator | `online_inference` — an emulator |
|---|---|---|
| what it does | ranks candidate parameter sets between rounds so the expensive model runs on fewer of them | replaces the process model in a runtime, consumed step by step rather than reviewed |
| the bar | **ranking**: Spearman rho and top-k recall against distance to the observation. Pointwise $R^2$ is measured and NOT gated | **pointwise accuracy**: daily $R^2 \ge 0.9$, normalised WITHIN each case (Step 8). Interval coverage is not gated |
| why that bar | a good $R^2$ with a bad ranking is useless to a search, which only ever asks "which of these is closest" | a prediction nobody reviews must be right, not merely correctly ordered |
| fine-tuning on observations | **forbidden**: ranking candidates against observations with a surrogate trained toward them is circular | legitimate, and it is how KGML converts a model surrogate into a predictive instrument |

**Ranking is on distance to the observation, `|y - observed|`, whenever the target declares one**, and on the predicted level when it does not; `acceptance.json` records `ranked_on` per target.

Three more decisions belong here, because each changes what every later number means:

- **Score the consumer's own objective, not only the per-target bars.** A search ranks on a joint quantity (a composite misfit, or the worst-target violation across all scored targets). Recompute that objective for every arm from its predictions in ONE shared script, rather than reading each arm's own report, and say where each arm places the process model's best case.
- **A top-k bar's demand depends on the size of the held set.** The same "top 10" is a finer resolution on a larger lattice. Quote every top-k verdict with the held-set size and with Step 4's attainability number. **The opposite end fails closed:** on a held set small enough that a random ranking reaches the bar with probability above 0.05 (`top_k_chance_p` in `acceptance.json`; about 40 rows for the `offline_search` bar, about 105 for the `online_inference` one), the ranking verdict fails, because the recall cannot tell skill from chance. So does any verdict whose metric could not be computed (missing predictions, a constant prediction, too few rows), and `notes` says which. The acceptance thresholds are the bars as implemented; whether they are the right bars for each consumer is an open design question (`TODO.md`), so say "fails the bar as implemented", never "fails" alone.
- **The viability classifier is off by default, and Step 10 turns it on** (`models/surrogate/viability.py`). A case with no `config/viability.yaml` is read as `collapse: {rule: none}`: every finished run with outputs inside their physical limits trains the target predictors, no classifier is fitted, and the search ranks on expected improvement alone, which already sinks a parameter set predicted to miss its targets. Run completion is still not usability: a run that did not finish, crashed, failed to score or produced an output outside its physical limits is unresolved, trains nothing, and is fixed and rerun first (the fitting script, the entry gate and the optimization tools refuse until it is, naming each run's route). Do not write a declaration up front. Write one only when Step 10 diagnoses **a regime boundary in the outputs**: the failing runs form a separate group whose outputs would distort the predictors. Its rule names a state of the modelled system, never a scored target, with the ensemble's gap as evidence; the PI approves it and sets the minimum number of collapsed runs below which no classifier is fitted. A poor fit is judged by the cost, never declared as a collapse.

---

## Step 1 — THE HOLD-OUT DESIGN IS A PHASE 0 DECISION, AND THIS IS THE STEP THAT GETS SKIPPED

**An independent validation lattice cannot be recovered later by re-splitting.** Every split of one scrambled Sobol' sequence draws train and test from the same point set. The only independent test is one **drawn with a different scramble seed and RUN**, and both are design-time acts. When a round is being designed and a surrogate is even possible later, set in the site config:

```bash
export A2MC_SOBOL_SEQ_VALID_SAMPLES=<a power of two; its size sets what a top-k bar demands, Step 4>
export A2MC_SOBOL_SEQ_VALID_SEED=<NOT the training seed>
export A2MC_VALID_MATRIX_FILE="${A2MC_USE_CASE_DIR}/parameters/<case>_valid_sobolseq<N>.txt"
```

`scripts/create_adapter_parameter_sample.py` draws it, refuses a seed equal to the training seed, asserts no validation point coincides with a training point, and says so plainly when a round is designed WITHOUT one. Run those cases like any other, then **hold them** until a surrogate exists.

- **Independent is not the same as remote.** A second lattice in the same box sits as close to the training points as a random hold-out does; its value is that nothing about it was chosen with the training data. When comparing distances, measure both sets against the same reference.
- **Name held files so they are visibly held** (`*_HELD.csv`, `*_HELD.npz`) and extract them without reading them.
- **Choose families, checkpoints and settings on an internal split of the TRAINING set.** Touch the held lattice once, for the final score, and record that it played no part in any selection: it is the build loop's final test, and the internal split is its validation partition.
- **Measure the random split's optimism as a paired comparison** against the lattice on the same arms, and state the training-size difference between the two.
- `scripts/fit_ensemble_surrogate.py --test-matrix` defaults to `A2MC_VALID_MATRIX_FILE` **and is used only when `--test-y` is given as well** (`fit_ensemble_surrogate.py`, `if a.test_matrix and a.test_y`). With the X and no Y the run falls back to a random split and says so in `split_kind`.

**When the round was designed without one**, say so in the acceptance report and quantify the optimism. `models/surrogate/splits.py` provides named strategies, each carrying its own `description` and `optimistic_about` into `acceptance.json`:

| split | what it tests | trap |
|---|---|---|
| `random` | interpolation inside the lattice | the historical default |
| `block` | sequence position | **the EASIEST hold-out, not a neutral control**: each new Sobol' point fills a gap between earlier ones |
| `shell` | distance from the cube centre | a Chebyshev radius is near 0.5 for every point past a few dimensions, so it degenerates to random while READING as extrapolation; `shell_split` uses the mean absolute deviation |
| `axis` | **extrapolation along one named parameter** | the honest test in high dimensions |
| `levels` | whole values of a label withheld: years, sites, treatments | Step 8 |

```bash
python scripts/fit_ensemble_surrogate.py --y-matrix <Y.csv> --learner rf --seed <seed> \
    --split axis --split-axis <PARAM> --split-side upper --out <dir>
```

> **It exits NON-ZERO when acceptance fails**, which is the normal outcome early on. Chain follow-up commands with `;`, not `&&`.

---

## Step 2 — assemble the data, and make every array check itself

The surrogate can only be as right as the arrays it is fitted to, and nothing downstream sees an extraction error.

- **Inputs:** the design matrix, every array aligned by case id. Leave the unperturbed base case out of a space-filling fit.
- **Scored outputs:** extract with the case's own reducers (`validation/targets.yaml` `reduce:`), through one extractor (`scripts/extract_flat_ensemble_targets.py`, or the model's trajectory extractor: `scripts/extract_ecosim_trajectories.py`, `scripts/extract_pflotran_trajectories.py`, `scripts/extract_ats_trajectories.py`, `scripts/extract_dvmdostem_trajectories.py` or `scripts/extract_ecosys_trajectories.py`), never a second reimplementation.
- **Trajectories:** know each output variable's temporal semantics before reducing it (`calibration-discipline` item 3c). A within-period cumulative is differenced WITHIN each period, so a reset cannot create a false negative; use the model's own calendar (a leap-year model drifts against a fixed 365-day stride). Self-check that the per-step sums reproduce each period's end value before reading anything into a sign.
- **Reduce-and-check, never reduce-and-trust**, at assembly on every set (training, held, reruns) and again in every later script that recomputes a scored value from trajectories; refuse to write on a mismatch. `models/surrogate/tiers.py` checks to 1e-4 RELATIVE per target against a floor from that target's own magnitude.
- **Drivers: every per-period input the model reads**, not only the weather: management, disturbance, schedules, boundary conditions. Read their dates and amounts from the files the cases actually read, in the model's own read order. Fix the encoding before any fit and never tune it on withheld periods. Drop columns that are constant across the training periods (`use_cases/EcoSIM_template/scripts/extract_ecosim_forcing.py` detects identically-zero columns), and flag an encoding that creates states training never saw. When the forcing should be unchanged from an earlier extraction, check that its statistics match.
- **Management exists only where the case and the model have it, so establish that before building a management driver.** A managed site carries a schedule of events (cuts, harvests, fertiliser, tillage) in the files its cases read. An unmanaged site has none. EcoSIM still reads both management files there, because the plant-management file declares the vegetation and emptying it means bare ground, but the per-year event count `nmgnts` is zero and the soil-management file says `'NO'` for fertiliser, tillage and irrigation (an unmanaged tundra case's setup: `use_cases/EcoSIM_Kougarok/memory/phase_results/20260826d_management_files_are_where_the_vegetation_is_declared/README.md`). So build no management driver and no post-management measurement (Step 8), and never remove the files from a model run. A model with no representation of management (PFLOTRAN and ATS on this branch) has no management data to look for. Disturbance events, where the model and the case have them, take management's place.
- **Mixed provenance:** when reruns of failed cases come from a later binary, check each rerun's design point byte for byte, read each row's binary and switches from its own run files, write a per-row provenance table, and state where those rows fall in the output distribution.
- **Viability labels come from the case's declaration (Step 0), or its default**, not from run status alone: where a collapse rule is declared, extract its state column beside the targets; in every case, resolve every unresolved run before any fit.
- **Plot the observations against the training and held envelopes, per target and over time.** Where an observation lies outside the envelope, any proposal "better than every sampled case" there is extrapolation by construction.
- **Large arrays live on project storage**, symlinked into the stem folder and gitignored, never in the repository or on a near-full home directory. Check that filesystem's own quota tool before a bulk write; `tools/check_resources.py --need-gb <N>` covers the repo's filesystem.

---

## Step 3 — audit the capability before choosing the arms

Write a short audit (its own log and stem) of what `models/surrogate/` and the fitting scripts can do **for this case's output shapes and scored reductions**, and list the gaps it finds. Answer each of these from the code at the time of the build, because the answers change:

| question | why it decides something |
|---|---|
| is there a reducer for every scored reduction? | if not, give each target its own masked series so an existing reducer returns exactly the scored value, and reduce-check it. **Never approximate** a scored reduction |
| which tier does the command-line fitter actually fit? | read the saved artifact's class. A comparison labelled with one tier has been run at another |
| does every fitter read the case's viability declaration? | one that labels by run status teaches a crash as a failure and, where a collapse rule is declared, a collapsed but completed run as viable |
| is the stopping record saved WITH the artifact? | if not, save it beside it; Step 6 cannot rank without it |
| is a declared constraint checked against data, or only by name? | Step 7 |
| are GPU fits deterministic? | if not, one fit per arm cannot separate arms closer than seed noise |
| where does provenance's `model_commit` come from? | it must be the binary that RAN the ensemble, not the checkout's current HEAD |
| which metrics live in the module and which only in a case template? | a metric in one case's template is not available to the next case |
| is there an attribution method for each family? | Step 9 |

**Then describe every arm before fitting it:** parameter count by module, receptive field (how many steps an output can see), and any window or state-reset ceiling; cross-check the counts against the fitted artifacts afterwards. Gaps that change the framework go to `TODO.md` tagged `(FRAMEWORK)`.

---

## Step 4 — can the ensemble support a surrogate, and can the bar be reached

```bash
python scripts/check_surrogate_gate.py --y-matrix <Y.csv>
```

**The gate is about the ENSEMBLE, not the fit:** whether enough cases sit inside the observational bands to be worth ranking. Read which targets it counted (scored targets only), and do not confuse its bands with a screening tolerance. It reads the case's viability declaration (Step 0) and refuses while any run is unresolved, so it is never evaluated over an ensemble with holes.

**A closed gate bounds what a fit may be QUOTED AS; it does not forbid the fit.** A learner comparison, a sensitivity model or a constraint model is still legitimate. What is not licensed is calling the result a calibration accelerator, and while the gate is closed any proposal better than every sampled case is extrapolation.

**Then check the bar is ATTAINABLE, before any fit is judged against it.** Compute the error $s^*$ at which an unbiased surrogate (the process model's own values plus Gaussian error) reaches the bar on average, per target and on the joint objective, in units of each target's observational band half-width, at THIS held-set size. Beside it, the spread of the true best $k$ cases within the band. If $s^*$ is far below the error any learner reaches, expect every arm to fail the bar for a reason that belongs to the bar rather than the surrogates. **$s^*$ explains a ranking failure; it does not prove one.** It assumes independent Gaussian error, and errors that track the truth can rank better than that model predicts: on one case a sequence emulator's top-10 recall on the worst-target objective lay above its $s^*$ ceiling (`use_cases/EcoSIM_Lusignan/memory/logs/20261022i_R2c_Why_The_Surrogates_Fail.md`). So a failure is called resolution-limited only on the measured ranking and regret on the consumer's objective (Step 10), with $s^*$ beside them. Express each arm's error over the whole lattice AND on the cases nearest the observation in the same unit, so the two can be compared directly.

**Then check the ranking is stable in ensemble SIZE**: a comparison run on a subset ranks families at that subset, and the order need not survive (`20260923d_*`). Sweep size on power-of-two Sobol' prefixes, scored on the held lattice, and read the edge (top-k) separately from the bulk (rho). **A learning curve extrapolates only as the slope it would need** to reach $s^*$, with its budget confound stated: fits stopped by their epoch or iteration budget vary data and training together (`20260924zc_*`).

**Search for an earlier attainability audit first** (`tools/prior_art.py <terms> --site <Case>`): the question is usually not new.

---

## Step 5 — climb the tier ladder, and skip a rung only on a WRITTEN reason

`VALID_TIERS` is the roadmap; `IMPLEMENTED_TIERS` is the registry. **A tier may be built when the tier below has EITHER a written acceptance failure on this ensemble, against a bar Step 4 showed to be attainable, OR a written justification, made without building it, that it cannot meet the need** (PI, 2026-10-27). A failure against an unattainable bar is recorded as resolution-limited and unlocks nothing.

**What counts as a justification.** It names the reason and cites its evidence, and it is written BEFORE the higher tier is fitted, in the stage log where the failure would otherwise have been recorded:

- **The tier below cannot produce what the use mode scores.** A scalar tier (S0, S1) returns one number per case per target, so it cannot meet an `online_inference` bar scored on daily trajectories within each case, whatever its accuracy.
- **A measured failure of that tier on an earlier round or case**, with the same model and the same kind of output, and the reason the failure transfers (cite the log and the number).
- **A property of the data that the tier below cannot represent**, shown from the data: for example, the scored quantity depends on a per-step driver that a parameters-only tier never sees.

"It probably will not work" is not a justification, and neither is one written after the higher tier was built to defend the choice. **The construction-time refusal is DORMANT** (the two tuples are identical), so this rule is carried by the convention and by review. The rung has been skipped with neither a failure nor a reason (`20260923j_*`): if you find yourself above S0 with nothing written beneath, run the missing rung, or, when a reason above applies, write it now and say that it was written late.

| tier | what it emulates | build it when |
|---|---|---|
| **S0** | `theta -> scalar`, viable cases only | the first rung in principle. **The command-line fitter fits S1**, so S0 needs the Python API; record which tier actually ran (Step 3) |
| **S1** | S0 plus split-conformal intervals, and a viability classifier when the case declares a collapse (Step 0) | S0 gives no uncertainty, or Step 10 diagnosed a regime boundary |
| **S2** | `theta -> y(t)`, a latent ROM, reduced to the scalar S1 predicts | the scalar tier fails and a time dimension is expected to help. **A rung that only matches the one below is evidence against that expectation** |
| **S3** | S2 plus knowledge: structural composition, admissibility clamps, or a physics loss | S2 fails, or the predictions are inadmissible (Step 7 decides what admissible means) |

**Two architectures live at S3 and they are not a fourth tier.** `S3Surrogate` is a latent ROM with composed targets. `KGMLEmulator` (`sequence.py`) is the sequence, driver-conditioned form: a trunk with per-flux branches, after Liu et al. (2024), whose encoder is a choice (`cell="gru" | "lstm" | "transformer" | "tcn"`, the last two causal by construction), with an optional `spatial_graph=[...]`. Because it is driver-conditioned it can be asked about conditions it never saw; Step 8 is how you find out whether it answers well.

**Keep the learner axis orthogonal to the tier axis.** `ridge`, `rf`, `gbm`, `xgb`, `gp` and `mlp` work at every ROM tier. A failure that reproduces across every AVAILABLE learner family, against an attainable bar, is a **tier-level** failure; a failure on one family is a bad default. Read the roster a comparison actually fitted from the RUN (`bakeoff.json`: `requested_learners` / `fitted_learners` / `failed_learners`), never from the registry; declare it with `--bakeoff-learners`.

- **When the objective depends on the targets jointly, fit them jointly as well as per target**: a joint fit can matter more than the family or the tier.
- **Score driver-conditioned emulators on the `offline_search` question too**, reduced to the scored scalars; the best ranker need not be a ROM.
- **When a family must be subsampled** (a Gaussian process is cubic in rows, and a multi-output GP in rows times targets), report the n it trained on and make sure the subsample contains the best rows.
- **Top-k recall moves a lot between fits**; do not rank arms on it without seed replicates.

**Pick the architecture family by the SHAPE OF THE SCORED OUTPUT**, and record the position of every family for the case (applies, measured, result), because a family ruled out by data shape is an answer:

| the output is | family | class |
|---|---|---|
| a scalar per target | the ROM tiers above | `S0Surrogate` … `S3Surrogate` |
| several correlated scalars at once | multi-output | `MultiOutputGPLearner`, `MultiOutputMLPLearner`, `VectorSurrogate` |
| a trajectory in time | sequence | `KGMLEmulator` |
| a field over a fixed grid | field | `FieldEmulator` (cnn / unet / fno) |
| a field that also evolves | space-time | `SpatioTemporalEmulator` (convlstm / fno) |
| values on an irregular network | graph | `GraphEmulator` (gcn / gat, static or temporal) |
| a solution operator, resolution-free | operator | `DeepONetEmulator` |

The scalar, multi-output and sequence families have been fitted on real ensembles; the field, space-time, graph and operator families have not, so treat them as capability rather than result. The GP's ARD length scales start at $\sqrt{d}$ and it warns when the optimiser fails to move them.

---

## Step 6 — compare architectures so the comparison means something

- **Change one thing at a time** and hold the training settings fixed. Add a control for any confounded axis (a deeper and a shallower version of the same kernel) and a guidance-off arm beside every guided one.
- **A parameter held numerically fixed is not held CONSTANT if the swept axis changes its meaning**: layer count across cell types, patience-in-epochs across data volumes, epoch budget across window lengths (`20260923a_*`).
- **A change to the input history, the window length or a carried state is also a change to the training procedure.** Where the gradient passes through the added steps (a history the recurrent network reads, a carried state not detached between windows), a fit can destabilise at a learning rate that trained smoothly before; lagged features and a detached state do not lengthen the gradient path. Record the gradient horizon and read every seed's training curve. `KGMLEmulator(skip_nonfinite_steps=True)` can keep a seed's checkpoint from before it diverged: its fit record reports the steps skipped per epoch and `recovered_fit`, and `max_nonfinite_fraction` stops a fit past a declared share. Record a recovered fit, or many skips, as the configuration diverging (the training-procedure mechanism, Step 10), not as a fit. A setting changed to stabilise the fit, such as a lower learning rate, is a second change, so run it on the baseline as well. Measured once, on a sequence emulator: adding a 365-day input history, at the learning rate the same network had trained smoothly at without it, destabilised all three fits that differed only in their random initialisation, and two of them diverged to non-finite weights (`use_cases/EcoSIM_Lusignan/memory/logs/20261029a_Pre_R3_Weather_Repeat_Runs_For_The_Emulator.md`).
- **Only rank fits that CONVERGED.** A fit whose best epoch is at or one before its last was stopped by its budget, and a budget does not penalise constructions equally. A construction with no epochs (a ROM) is the control that isolates the budget (`20260924zc_*`).
- **Run every arm on both protocols**: conditions seen in training, and conditions withheld (Step 8). **Never choose an architecture for an extrapolation use on the seen-conditions protocol**: arms that tie there can differ widely, and reorder, on withheld conditions.
- **Seed-replicate the leading arms before reporting an order.** Seed noise differs by architecture, so a gap that is large for one arm can be noise for another. Within a build, judge an attempt against the one before it on PAIRED seeds: the same seed list and the same partitions, with each seed's change reported per target and per condition beside the mean. State the bar as a paired change set before the fit (for example, a minimum change in the paired mean with every seed moving the same way), not as beating the earlier attempt's seed range, which widens with every seed run. Start from three seeds and add more while the decision stays unclear; a smoke run or a deterministic diagnostic needs one. A seed that diverged or collapsed stays in the report and in the count. The same seed gives two different architectures different starting weights, so pairing is tightest when the network is unchanged and only the data or the input history differs.
- **Smoke-test every arm and protocol end to end before spending GPU time.** A target with no observation is `None`, not NaN.
- **Never edit a script that queued tasks will read when they start**; fix the template and restage.

---

## Step 7 — constraints and knowledge guidance: verify them in the model's OWN output first

**A declared constraint is enforced exactly whether or not the process model obeys it.** So the question is never whether the operator works, but whether the constraint is true of the model.

- **Before declaring a sign or bound constraint**, measure that target's violation rate in the model's own training output, overall and by season or regime, and derive the constraint from the model's accounting: a NET flux can be negative by design where a gross flux cannot. If the model's output violates it, do not declare it.
- **Before building a loss on a conservation law**, measure how closely the law closes in the model's output, on THIS training ensemble (it changes between ensembles and binaries), and pass that as the tolerance; `mass_balance_tol` has no default for this reason. **A relative hinge's DENOMINATOR matters more than its tolerance**: dividing by a quantity that reaches zero (a flux in its dormant season) explodes, so `mass_balance_scale` is a required, declared choice.
- **Find out where a constraint acts**: in the loss (soft), in the architecture (an exact composition), or only at prediction (a clamp). A prediction-only constraint can be ablated on the same fitted network without refitting; do that ablation.
- **Cost every constraint under both use modes** (ranking, and daily skill), and report the model's own violation rate and a guidance-off control beside the guided arms. Guidance can cost a little accuracy.
- **What guidance buys is an exact structure where the structure holds in the model** (an identity the model's own accounting satisfies, a balance it closes). It does not buy accuracy by itself, and a wrong constraint removes model output while reading as a gain.
- **When one target is far worse than its neighbours**, look for something specific to it (a constraint, a reducer, a sign) before blaming the architecture.

---

## Step 8 — score it, and score the RIGHT THING

```bash
python scripts/fit_ensemble_surrogate.py --y-matrix <Y.csv> --learner <fam> --out <dir>   # writes acceptance.json
```

- **Normalise WITHIN the case, not across the ensemble.** A pooled $R^2$ divides by the between-case variance, which a parameter sweep makes large. Score each case against its own mean and report the median and the share of cases clearing the bar, where a case with any missing prediction counts as not clearing it (`per_case_r2`, `summarise_per_case_r2`, which reports `n_cases_eligible` and `n_cases_incomplete`; `require_r2_normalisation` refuses a trajectory report that does not say which it used). **Also report an anomaly $R^2$** with each case's mean seasonal cycle removed, since a shared cycle inflates within-case skill. Pooled skill can come out lower than within-case skill as well as higher, so report both.
- **For an `online_inference` artifact the case hold-out is not sufficient.** With every forcing period in training, a network can approach a lookup keyed on position in the record. **Withhold whole conditions and predict them** (`levels_split`), keeping the case split byte-identical so the only variable is the conditions. A withheld period may be terminal or interior: `KGMLEmulator.fit(..., exclude_steps=<boolean mask over the time axis>)` keeps an interior one out of training and selection, and no window spans it, so the record on either side is not joined into one window. Before withholding a period, check that no training period copies it (the build loop, item 2). A target the network computes from others (NEE as GPP − RA − RH, the hierarchical wiring) inherits its parents' errors and adds none of its own: on one case's withheld years NEE scored 0.232 from its own branch and 0.256 computed from its parents' predictions (`memory/dev_logs_adapterkit/20261027f_Surrogate_Build_Workflow_Review.md`, recommendation 7). So a poor derived target points at its parents, not at the wiring.
- **Diagnose a withheld-period failure by where the error lands**: the share of error in the days after management or disturbance events (where the case has them, Step 2) over those days' share of the record, on both protocols and every arm. Error that concentrates after events points at a missing driver (Step 2).
- **Write the falsification bar down before a refit**: the paired change needed on named outputs (Step 6: per seed, against the same seeds of the attempt it is judged against), what the event concentration must do, and no cost on the seen-conditions control. Run the replicate in the same batch.
- **Before a refit, estimate from the last attempt's saved predictions how much of the error the change's mechanism could explain, and write the estimate and its assumptions beside the bar.** The estimate applies one stated correction to the existing predictions: for a slow state the inputs do not carry, remove the linear trend of each case's error over the scored days; for a window reset, bring each window's first days to the error of days inside the window. `scripts/diagnose_surrogate.py trajectory` computes both for every arm (`trend_oracle`, `window_reset_sensitivity` in `models/surrogate/diagnose.py`), the second wherever the artifact declares that its windows start blind. The estimate is a mechanism diagnostic, not a ceiling: a retrained network can gain more than the correction reaches, or less. Use only a correction that leaves a correct prediction unchanged. An estimate far below the bar says the mechanism is unlikely to pass alone, so the attempt should test something else as well; it does not cancel the attempt. Measured once, on a sequence emulator: both estimates predicted the next attempt's gain in within-case daily $R^2$ to within about 0.01, and each was exceeded on one of the two validation sets it was computed on, which is why neither is a ceiling (`use_cases/EcoSIM_Lusignan/memory/logs/20261029a_Pre_R3_Weather_Repeat_Runs_For_The_Emulator.md`).
- **SELECTING a checkpoint is a separate act from SCORING it.** The best-validation epoch is chosen on a split over CASES on the training steps, which for an extrapolation use can be anti-correlated with the capability (`20260923j_*`). Select on a hold-out of the CONDITIONS, and treat a case-split validation curve as a training diagnostic. For the sequence emulator that is `KGMLEmulator.fit(..., val_steps=<boolean mask over the time axis>)`: the masked steps are never trained on and the checkpoint is chosen on them. Selection and test must be DIFFERENT conditions, so the final test never reaches `fit`: a terminal period by leaving it out of the arrays, an interior one by `exclude_steps`; `fit_info.json`, saved beside the weights, records what the checkpoint was selected on. The other torch emulators (`_nn.fit_torch`) still select on cases.
- **Assert the baseline rather than trusting it**: re-derive any shared split and assert it against the earlier run's saved case list, and assert the baseline's actual values match on the compared days.
- **A reloaded artifact must predict identically on the device it was fitted on**; on another device (a GPU fit analysed on CPU), quantify the difference and confirm every reported metric reproduces.
- **State the emulator's scope by the protocol that holds**: an emulator that passes only on seen conditions is an emulator of those conditions.

---

## Step 9 — interpret: weights, parameters, attribution

What the surrogate has learned about the parameters is checked against what the process model does, never asserted from the surrogate alone.

- **Attribute by differentiating the reduced scored quantities** with respect to standardised parameters at the held inputs, per standard deviation, normalised per target. Compare it with the process model's own given-data sensitivity on the same cases (`scripts/given_data_sensitivity.py`); for variance-based indices of the surrogate itself, `scripts/surrogate_sobol_indices.py`.
- **Compare only over the parameters the reference resolves above its noise floor.** Setting unresolved pairs to zero creates a tie block that lowers a rank correlation mechanically.
- **Run a matched-estimator control**: apply the reference's estimator to the emulator's predictions on the same cases, and state the reference's own ceiling at that sample size. Without it, a disagreement cannot be told apart from estimator noise.
- **Use the disagreement between architectures as the detection threshold** for any claimed shift.
- **Match the attribution window to the question**, and first check that the reference itself differs on that window, or the comparison has no power.
- **Input-weight norms are necessary, not sufficient**, and attribution agreement does not track ranking skill: report both. When an initialisation is rebuilt, verify it by correlation against a different-seed control, not by a norm-ratio threshold.

---

## Step 10 — DECIDE: name the mechanism, then attempt again or exit

A surrogate that fails its bar on validation has failed for a reason, and the remedies differ in whether the build can continue at all. Measure the attempt with the shared diagnosis rather than a new case script, then read its signatures and decide (the exits are in the build loop above):

```bash
python scripts/diagnose_surrogate.py trajectory --pred <arm>/heldout.npz [--pred ...] --truth <truth.npz> \
    --out <attempt stem> --reference-years <y0> <y1> [--events <dates.csv>] [--drivers <drivers.npz>] \
    [--blocks <y0-y1> ...] [--scope "new conditions"] [--ledger <build ledger>]
python scripts/diagnose_surrogate.py ranking --pred <arm>=<pred.csv> --truth-csv <Y.csv> --targets-yaml <targets.yaml> --out <stem>
```

Training years with gaps (an interior test period) are given as `--reference-list <years>`, and scored years as `--scored-list`. It writes `diagnosis.json`, `diagnosis.txt` and one figure, prints the signatures present by provisional rules, and refuses predictions that touch a declared final test. Every arm also gets the two estimates of Step 8, and with `--drivers` the command measures how new the scored period is on every driver jointly and in sequence (`condition_coverage`), with each arm's daily error set against it. Whether an arm's windows start blind is read from its artifact, which every emulator class declares, and `tools/surrogate_build_ledger.py close-attempt` refuses a diagnosis that does not say. A quantity it does not compute is the first of the three questions every attempt answers: add it to `models/surrogate/diagnose.py` with a test, not to the case.

| mechanism | its signature | remedy | the build |
|---|---|---|---|
| **training procedure** | the best epoch at or next to the last; a checkpoint selected on cases for an extrapolation use; the gap between arms smaller than the gap between seeds; seeds that diverge, or a recovered fit that skipped many non-finite steps (Step 6) | converge, select on held-out conditions (Step 8), replicate seeds; stabilise a diverging fit and run the baseline at the same setting (Step 6) | continues |
| **missing driver** | on withheld conditions, the error share in a window after events far above that window's share of the record, and near 1 on seen conditions | add the driver from the files the cases read (Step 2), where the case and the model have it | continues |
| **a state the inputs do not carry** | a trend in the truth across the record; an average year built from older blocks scores worse than one from newer blocks of the same length; a bias of one sign in every arm. The sequence emulator restarts each 365-day window from a fresh hidden state, or from one warmed on an input history (`warmup_days`) no longer than a year, so a state that builds over years is invisible unless an input carries it | carry the state (the build loop, item 3); estimate what carrying it could explain first (Step 8), then test the mechanism by supplying it in a diagnostic attempt | continues if the state can be predicted and the ensemble records it; otherwise exit 3 |
| **extrapolation in conditions** | seen conditions pass and withheld ones fail, with no event concentration. The validation drivers may lie outside the training range, or inside it while the sequence of conditions is new: on one case only 0.1% of test days were outside the range, and the emulator still scored 0.79-0.86 on the unseen years against 0.91-0.95 on the training days (`use_cases/EcoSIM_Lusignan/memory/logs/20261028b_distinct_weather_split_emulator_r02.md`) | narrow the declared scope, or vary the conditions in the ensemble: more distinct conditions, not only a wider range. Before spending an attempt on capacity, memory or architecture, audit the training conditions: count the distinct ones (copies found by content, not by label), and check whether the withheld condition lies inside them jointly and in sequence, not only driver by driver (the diagnosis's condition coverage), along with the states and events it starts from. Few distinct conditions is then a hypothesis, to be told apart from a missing input or a training limit by where the error lands | exit 5 or exit 3 |
| **accuracy or coverage of the joint objective** | per-target errors are acceptable but compound in the joint objective, or the region near the observation is thinly sampled | joint fitting, converged fits, more cases where it matters | continues |
| **a regime boundary in the outputs** | the errors concentrate in one group of runs, and that group is separated from the rest by an empty interval in the outputs (every target near zero, say), not a continuum; a fit on the rest alone meets or clearly approaches the bar | declare a collapse rule on that group (Step 0), with the gap as evidence and the PI's approval: it turns on the viability classifier and fits the predictors on the rest | continues |
| **resolution of the bar** | the measured ranking fails in every arm, on the per-target bar AND on the consumer's objective, with the regret and the error near the observation measured. Step 4's $s^*$ explains it and does not prove it | not more global data: **local data where the search goes** (the closed loop, Step 11), or a bar matched to the consumer | to the closed loop; exit 2 when the bar decision is all that is left |

**The diagnosis shows signatures; the agent decides.** Two can show at once, and a mechanism outside the table is recorded as "other" with its evidence. The numbers these signatures took on two real builds are in `docs/49_Surrogate_Build_Loop_Plan.md`, Section 5.3; they are examples, not thresholds.

**Report the cost of a failure as regret** in the consumer's objective: how much worse the surrogate's pick is than the true best. A failed bar with small regret and a failed bar with large regret are different results.

---

## Step 11 — surrogate proposals are verified by running the process model

A surrogate's proposal is a hypothesis. The search machinery is `tools/bayesian_optimization/` (`bo_loop.py`, `acquisition.py`, `objective.py`, `bo_closed_loop.py`; stages in `docs/45_*`); a trained emulator can propose too. Either way:

- **Make proposers comparable**: the same search space, generators, log scales and objective, imported from the consumer rather than copied, and a candidate seed distinct from every earlier draw.
- **Keep picks apart and know where they are**: a minimum separation between picks, each pick's L-infinity distance to its nearest training case, and how the picks cluster compared with chance.
- **If the scorer cannot see failure, add a viability screen** and test it on the held lattice against a bar it could fail before using it.
- **Record every surrogate's prediction of every pick BEFORE the process model runs**, and use the surrogate's own prediction for the incumbent as the yardstick, since its bias near the incumbent shifts every comparison.
- **Check the scoring path**: re-predict the proposer's own picks from the saved artifact, with a negative control that must refuse.
- **Re-stage the incumbent through the same staging path as a reproduction control**, and require it to reproduce the ensemble's own output exactly. Give every staging check a negative control, and confirm the launcher's inputs exist.
- **Run the picks on the binary the surrogate was trained against** and, where a next round is planned, on that round's binary too, asserting each task's binary hash.
- **Measure against the incumbent, and against an equal-budget space-filling batch** run the same way: that batch is the control that says whether the surrogate beat chance.
- **Expect the winner's curse.** A search that picks its own lowest predictions is optimistic about them; report proposer-minus-model by proposer and by near versus far picks, and run a second proposer seed to separate where the batch lands from which points it picks.
- **Do not rank verified picks with a surrogate whose error exceeds their spread.**
- **When verified picks stall, break the misses down per target.** Several targets missed together at once point at the parameter space, not the search.

---

## Step 12 — promote, then package. In that order

**First: is the acceptance report still the BINDING verdict?** A promotion is bound by content hash to its report AND to the model's own files (`spec.json`, `tier.json` and the class's weight files), so a re-fit, or weights replaced under an unchanged report, invalidates an approval. The more common case is that the artifact and its report are unchanged while a later, harder test has moved what the artifact should be believed to do. Record that on the report: `python tools/promote_surrogate.py supersede <dir> --by "<the test that decides now>" --reason "..."`. Promotion and packaging then refuse it, even for review.

**A sequence emulator's report comes from the shared writer, never by hand:**

```bash
python scripts/write_trajectory_acceptance.py --artifact <dir> --pred <heldout.npz> [--truth <truth.npz>] \
    --scope "new conditions" --protocol "withheld conditions" --protocol-detail "<what was withheld>" \
    --final-test --ledger <build ledger>          # the build's ONE read of its final test
```

It records the scope the emulator claims, the protocol its verdict was measured on, and, with `--final-test`, the final test's partition and the frozen weights' hashes. Without `--final-test` it writes a validation report, which informs the build and cannot be promoted. **Promotion refuses, with or without `--force`:**
- a superseded report;
- a report from a diagnostic attempt;
- a report with no final-test read, whatever its use mode: the verdict was read on validation only;
- for `online_inference`, a report that declares no scope, or whose protocol does not test that scope ("training conditions" needs held-out cases, "new conditions" needs withheld conditions);
- a final test read on weights other than those on disk.

A ranking surrogate's final test is its independent lattice, read once: `scripts/fit_ensemble_surrogate.py --test-matrix <X> --test-y <Y> --final-test [--ledger <build ledger>]`. Without `--final-test` that fitter writes a validation report, and with `--ledger` it refuses a validation read that touches the build's final test.

The writer refuses a second final-test read on the same weights, and a validation report whose predictions touch the final test.

**`AcceptanceReport.passed` is necessary and not sufficient**: the metrics test skill and not relevance, physical plausibility is a judgement, and the split may be optimistic and still pass.

```bash
python tools/promote_surrogate.py review  <dir>
python tools/promote_surrogate.py promote <dir> --basis "<what you checked BEYOND the metrics>" --reviewed-by NAME
python tools/package_surrogate.py <dir> --out <bundle> --tar \
    --report <use_cases/<Model>_<Case>/reports/<stem>/> \
    --figure <the phase_results figure a reviewer needs>.png
cd <bundle> && python load_surrogate.py            # verify it loads
```

`--basis` is required; a promotion with no stated basis is a rubber stamp. The bundle carries the artifact, a copy of `models/surrogate/*.py`, a loader and a manifest, and loads with A2MC absent; it refuses an unpromoted artifact unless `--allow-unpromoted`, which stamps the README. **Ship the REPORT, not just the figures** (`--report`). **Anything added to a bundle after packaging is not in the manifest**, so `sha256sum -c` passes without checking it: use `--report` / `--figure` / `--include` at package time. **Fill every provenance field**, with `model_commit` taken from the binary that ran the ensemble (Step 3); `Provenance.mismatches` compares only fields populated on both sides, so an unstamped artifact is silently unprotected.

---

## Throughout — records, compute and storage

- **Search prior art before measuring** (`tools/prior_art.py`); a question about a surrogate's limits has usually been asked before on this or another case.
- **Every job goes in the run ledger** (`tools/submit_run.py`; settle with `tools/record_run_status.py settle`) with a watcher, a Monitor and a heartbeat (`arm-hpc-monitoring`); chain dependent jobs with `afterany`. **Run job Python unbuffered** (`python -u`), or a batch log stays empty while the job progresses.
- **Budget honestly**: a per-target GP on several thousand rows takes hours; a sequence-emulator arm runs for hours per GPU task, on its own GPU allocation, and a GPU allocation is accounted separately from CPU hours. Prefer partial-node shared jobs; if twin jobs are submitted as a hedge, each checks the other with `sacct -P` and cancels or exits, and each gets its own ledger record.
- **Give long analyses a `--figures-only` mode** that redraws from saved CSVs, and checksum the CSVs before a redraw.
- **Every figure and its caption are checked against the data after viewing** (`plotting`): name the protocol or window in a derived figure's title, and map every report copy back to its canonical figure in the stem.
- **Correct a withdrawn conclusion everywhere it appears, in one pass**, and give each claim in the report its "not established" and "what would settle it".

---

## Guardrails

- **Never skip a rung of the ladder without a written failure or a written reason** (Step 5), and never call a failure tier-level before Step 4 shows the bar is attainable.
- **Never declare a constraint the model's own output violates** (Step 7).
- **Never report a proposal as an improvement before the process model has run it** (Step 11).
- **Convergent evidence is not confirmation.** Two derivations that agree may be two readings of one observation; agreement raises the priority of the direct test, never the confidence that it is unnecessary (`20260923h_*`).
- **Never re-split your way to an independent test**, and never hand-type `split_kind`: use a splitter and let it describe itself.
- **Never quote a case hold-out, or a pooled $R^2$, as evidence for an emulator.** Withhold the conditions, normalise within the case.
- **Never read the final test twice, and never diagnose on it.** A final test that failed becomes validation (the build loop, item 2).
- **Never give the emulator that ships a model-generated state as an input.** Predict and carry it, or supply it only in a diagnostic attempt (the build loop, item 3).
- **Never promote and package in one motion without checking the acceptance report is still BINDING.**
- **An artifact bound to a superseded scoring convention is invalid**, even though it loads and predicts plausible numbers.
- **Check the bundle survives its DESTINATION**: a destination repo may ignore `*.pt`; run `git check-ignore -v <bundle>/artifact/*.pt` there.
- **Run the packager on a REAL artifact early**, not at hand-over time (`20260913f_The_Packager_Meets_A_Real_Artifact.md`).

## Cross-references

- **Reciprocal skills** — `plotting` (every figure here follows it), `phase0-design` (where Step 1's validation design is decided), `phase1-exploration` (produces the Y matrix a surrogate trains on).
- `docs/49_Surrogate_Build_Loop_Plan.md` — the build loop's design, the two builds it was drawn from, and its implementation stages.
- `models/surrogate/README.md` — the module's own tier and architecture reference; `docs/41_Surrogate_Module_Design_And_Implementation_Plan.md`, `docs/42_Multi_Objective_Bayesian_Optimization_Plan.md`, `docs/45_BO_Stages_S2_S3_Implementation_Plan.md`, `tools/bayesian_optimization/README.md`.
- Backing commands: `tools/surrogate_build_ledger.py`, `scripts/diagnose_surrogate.py`, `scripts/write_trajectory_acceptance.py`, `scripts/check_surrogate_gate.py`, `scripts/fit_ensemble_surrogate.py`, `scripts/extract_flat_ensemble_targets.py`, `scripts/given_data_sensitivity.py`, `scripts/surrogate_sobol_indices.py`, `tools/promote_surrogate.py`, `tools/package_surrogate.py`, `tools/prior_art.py`.
- **A complete worked example of every stage**, one case's emulator build on an 8,193-case training ensemble with an independent 512-case lattice: the report `use_cases/EcoSIM_Lusignan/reports/20261021a_R2c_Emulator_Build_And_Architecture_Comparison/` and its logs in `use_cases/EcoSIM_Lusignan/memory/logs/`, stems `20261021c` (data), `20261021d` (capability audit), `20261021e` (tier and learner comparison), `20261021f` (sequence architectures), `20261022a` and `20261022j` (a constraint the model violated), `20261022b` and `20261022e` (withheld years and management drivers), `20261022c` and `20261022d` (attribution and its matched control), `20261022f` and `20261022g` (proposals verified on the model), `20261022i` (attainability). That case's script templates in `use_cases/EcoSIM_Lusignan/scripts/` show the adapted forms.
- The earlier, smaller worked example on the same case: `use_cases/EcoSIM_Lusignan/memory/logs/20260912{a,b,c,d}_*.md` and `20260913b_*`.
- Why the acceptance bar fails across cases, and the audits behind Step 4: `memory/dev_logs_adapterkit/20261022d_Why_The_Surrogates_Fail_And_The_Manuscript_They_Outran.md`, `20260916j_*`, `20260916k_*`.
- The procedure this was first distilled from: `memory/dev_logs_adapterkit/20260913a_The_Surrogate_Building_Procedure.md`; **the open gaps**: `20260913e_The_Surrogate_Gap_Register.md`.

## Notes

- **Branch fit:** `models/surrogate/` exists only on `adapter-kit`; this skill has no meaning on `main` until that module is adopted there.

