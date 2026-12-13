---
name: model-parity
description: 'Keep distopf.pyomo_models, distopf.cvxpy_models (scalar CVXPY) and distopf.cvxpy_models_performance (vectorized CVXPY) in parity. Use when: adding or changing a constraint, variable, parameter, device provider, build option, objective, extension, validation rule or result table in any of the three model packages; porting a Pyomo fix to CVXPY; a parity test in tests/cvxpy_models or tests/cvxpy_models_performance fails; reviewing a change that touched only one of the three packages.'
argument-hint: 'Describe the change: e.g. "added battery_q_limits to pyomo battery provider"'
---

# Keep the Pyomo, CVXPY and vectorized CVXPY models in parity

DistOPF builds the same optimization model in three packages. A change to one
is not finished until the other two have the same change and the parity tests
pass. This skill is the checklist. Two companion skills hold the translation
rules:

- [port-pyomo-to-cvxpy](../port-pyomo-to-cvxpy/SKILL.md): Pyomo -> scalar CVXPY (`cvxpy_models`)
- [vectorize-cvxpy-model](../vectorize-cvxpy-model/SKILL.md): scalar CVXPY -> vectorized CVXPY (`cvxpy_models_performance`)

Read this file first, then the companion skill for each step you do.

## The three packages

| Package | Role | Variables | Used by |
|---------|------|-----------|---------|
| `src/distopf/pyomo_models/` | **Source of truth.** Default backend, IPOPT. | `pyo.Var` indexed by sets, e.g. `m.p_bat[dev, ph, t]` | `run_opf(wrapper="pyomo")`, `Case.to_pyomo_model()` |
| `src/distopf/cvxpy_models/` | 1:1 readable mirror of Pyomo. Same function names, same rule bodies. | `VarDict` of scalar `cp.Variable`, e.g. `m.p_bat[dev, ph, t]` | Reference only; parity tests |
| `src/distopf/cvxpy_models_performance/` | Vectorized mirror of `cvxpy_models`. Fast. | One `cp.Variable` array per quantity, shape `(n_rows, n_steps)` | `run_opf(wrapper="cvxpy")`, `formulation="sdp"`, `Case.to_cvxpy_model()` |

Direction of porting is always **Pyomo -> scalar CVXPY -> vectorized CVXPY**.
The tests follow the same chain: `tests/cvxpy_models/` compares scalar CVXPY
with Pyomo; `tests/cvxpy_models_performance/` compares vectorized with scalar.
`tests/test_battery_dynamics.py` checks all three at once.

Exception: SDP relaxations (`sdp_relaxation`, `sdp_diagonal_relaxation`,
`sdp_test1`, `common/iterative_sdp.py`) exist only in
`cvxpy_models_performance`. They have no Pyomo or scalar counterpart and need
no porting.

## What "parity" means

All of these must hold after your change. The parity tests check them.

1. **Constraint names.** The same set of constraint names in all three models
   for the same case and options. When a provider has devices but no row
   qualifies for a constraint (for example no battery is in `Q` mode), the
   constraint is still registered with zero rows. (When the case has no devices
   of that kind at all, all three providers return early from
   `add_constraints` and register nothing; keep that consistent too.)
2. **Variable names.** The same set of variable names in all three.
3. **Index keys.**
   - Scalar CVXPY constraint and variable keys equal the Pyomo keys exactly
     (same tuples, same order of elements, e.g. `(device, phase, t)`).
   - Vectorized `ConstraintRecord.rows` equal the scalar keys with the
     trailing time element removed.
   - Vectorized variable `.size` equals the number of scalar `VarDict` entries.
4. **Numbers.** Objective and solution tables (`voltages`, `p_flow`, `q_flow`,
   device tables) agree to about `1e-5` (`1e-4` on voltages/flows in device
   tests). See "Accepted differences" for known exceptions.
5. **Build options.** The same keyword option is accepted by all three
   factories and has the same meaning.
6. **Validation.** Bad input raises the same error from all three. This is
   automatic when the CVXPY code calls the shared Pyomo validator (see
   "Shared code").
7. **Results.** The same DataFrame names and columns from Pyomo results,
   `cvxpy_models.CvxResult` and `cvxpy_models_performance.CvxResult`.

## File map

Same relative path in every package unless noted.

| Pyomo file (`pyomo_models/`) | Scalar CVXPY (`cvxpy_models/`) | Vectorized (`cvxpy_models_performance/`) |
|------------------------------|-------------------------------|------------------------------------------|
| `network/bfm.py` (sets, network params, flow vars) | `network/bfm.py` | `network/bfm.py` |
| `network/bfm_constraints.py` | `network/bfm_constraints.py` | `network/bfm_constraints.py` |
| `common/common_constraints.py` (voltage, thermal, circle, octagon) | `common/common_constraints.py` | `common/common_constraints.py` |
| `common/objectives.py` | `common/objectives.py` | `common/objectives.py` (plain functions + `*_rule` aliases at the bottom) |
| `common/factory.py` (`BUILDER_OPTIONS`, device list) | `common/factory.py` (`_standard_devices`) | `common/factory.py` (`_standard_devices`) + `common/config.py` (`ModelConfig`) |
| `common/registry.py` | `common/registry.py` | `common/registry.py` (+ `port_to_bus_matrix`) |
| `common/results.py` | `common/results.py` (`CvxResult`, device-bus map) | `common/results.py` (`_DEVICE_BUS_MAP`, `_ZONE_VARS`) |
| `common/solvers.py` | `common/solvers.py` | `common/solvers.py` |
| `devices/load.py`, `generator.py`, `capacitor.py`, `battery.py`, `regulator.py` | same names | same names |
| `devices/line_charging.py`, `devices/transformer_shunt.py` | **no file**: the factory imports the Pyomo providers directly (they only read `model.v2[bus, ph, t]`, which works on a `VarDict`) | own files that call the Pyomo provider for parsing, then convert to arrays |
| `extensions/mpssd/`, `extensions/capacity_expansion/` | same layout | same layout |
| `common/data.py`, `device_data.py`, `model_types.py`, `protocol.py`, `injection_providers.py`, `power_flow_result.py` | **shared, not copied** (imported from Pyomo) | **shared, not copied** |
| (none) | (none) | `common/config.py`, `common/iterative_sdp.py` (CVXPY only) |

Other places that may need the same edit:

- `src/distopf/wrappers/pyomo_wrapper.py` and `src/distopf/wrappers/cvxpy_wrapper.py`:
  both pop known keyword options from `kwargs` before calling the factory.
  A new option or objective that users reach through `run_opf()` must be
  handled in both.
- `src/distopf/cvxpy_models_performance/readme.md`: the "Variables" table.
- `src/distopf/cvxpy_models/todo.md`: record any gap you leave open.
- Each package's `__init__.py` `__all__`, if you add a public objective or function.

## Shared code: import it, never copy it

- Data parsing, validation (`validate_*_data`), `NetworkContext`, `cell_text`,
  `cell_opt_float`, `check_phases`, `finish_validation`, `parse_phases`,
  `ControlVariable`, and small pure helpers (for example `_q_range_with_fixed_p`,
  `_battery_data`) live in `pyomo_models`. The CVXPY packages import them.
- When you add a new pure helper (no `pyo.` calls) in a Pyomo device module,
  import it in the CVXPY modules instead of rewriting it.
- When you add a new validation rule, put it in the Pyomo validator only. Both
  CVXPY packages get it for free.
- The vectorized package usually builds its parameters by calling the scalar
  package's `create_*_parameters` and converting the dicts to arrays (see
  `cvxpy_models_performance/devices/load.py`). Reuse that pattern.
- Device modules must not import each other (battery must not import from
  generator). Shared math goes in `distopf/utils` (for example `utils/ngon.py`).

## Procedure

### Step 1: Classify the change

Write down which of these you are doing. Each has its own touch points below.

- A. New or changed **constraint** in an existing provider
- B. New or changed **variable** or **parameter**
- C. New **device provider** (new data table)
- D. New **build option** (a keyword argument to `create_lindist_model`)
- E. New or changed **objective** or penalty
- F. New or changed **result table** or dual
- G. Change to **validation** or data parsing only
- H. Change to an **extension** (`mpssd`, `capacity_expansion`)

### Step 2: Make (or read) the Pyomo change

If the change is already in Pyomo, read the diff (`git diff`, `git show <sha>`)
and list, for every touched function: constraint names, variable names,
index sets, the rule body, and when the rule returns `pyo.Constraint.Skip`.

If you are starting the change, write it in Pyomo first.

### Step 3: Port to `cvxpy_models` (scalar)

Follow [port-pyomo-to-cvxpy](../port-pyomo-to-cvxpy/SKILL.md). Keep the same
function name, the same constraint name string, the same index sets in the
same order, and the same skip conditions. The rule body should read almost
line for line like the Pyomo one.

### Step 4: Port to `cvxpy_models_performance` (vectorized)

Follow [vectorize-cvxpy-model](../vectorize-cvxpy-model/SKILL.md). Keep the
same function name and constraint name. Build one expression for all selected
rows and all time steps.

### Step 5: Update the touch points for your change type

| Type | Pyomo | Scalar CVXPY | Vectorized CVXPY |
|------|-------|--------------|------------------|
| A constraint | provider `add_constraints` calls the new `add_*` | same call, same order | same call, same order |
| B variable | `pyo.Var(...)` in `create_components` | `VarDict(...)` in `create_components` | `model.add_var(...)`; add a row to the `readme.md` "Variables" table |
| B variable owned by a device (keyed by device) | - | add it to the device-bus map in `common/results.py` (`"p_bat": "bat_bus_by_device"`) | add it to `_DEVICE_BUS_MAP` in `common/results.py` |
| B parameter | `pyo.Param(...)` | `ParamDict(...)` | NumPy array built from the scalar dict |
| C device | new `devices/<name>.py`, add to `create_lindist_model` and `create_nl_branchflow_model` device lists, and to every extension factory that lists devices | new file (or import the Pyomo provider if it only indexes model vars), add to `_standard_devices()` | new file, add to `_standard_devices()` |
| D option | add the name to `BUILDER_OPTIONS` in `common/factory.py` (otherwise `TypeError`) | nothing (accepts any kwarg) | add a field with the same default to `ModelConfig` in `common/config.py` |
| D option (via `run_opf`) | `wrappers/pyomo_wrapper.py` | - | `wrappers/cvxpy_wrapper.py` |
| E objective | function in `common/objectives.py` | same name, same math | plain function + `*_rule` alias at the bottom; export in `__init__.py` if Pyomo exports it |
| F result | `common/results.py` | `common/results.py` | `common/results.py` |
| G validation | Pyomo validator only | nothing if it imports the validator | nothing if it calls the scalar/Pyomo builder |
| H extension | `extensions/<ext>/` (+ `extra_options` in its factory) | `extensions/<ext>/` | `extensions/<ext>/` (factory uses `create_extended_lindist_model`) |

### Step 6: Add or update tests

Put new tests next to the existing ones and copy their helpers:

- Pyomo vs scalar CVXPY: `tests/cvxpy_models/test_cvxpy_parity.py` (structure,
  basic numeric) or `test_cvxpy_parity_extended.py` (options, multi-period, MI).
- Scalar vs vectorized: `tests/cvxpy_models_performance/test_devices_parity.py`
  (devices), `test_core_network_parity.py` (network, objectives),
  `test_extensions_parity.py`.
- Behaviour that must hold in all three (for example a physical identity):
  parametrize over the three families like `tests/test_battery_dynamics.py`
  (`FAMILIES` list).

Minimum for a new constraint or variable:

1. The existing structure tests already compare name sets and keys. Make sure
   at least one test case actually creates rows for your constraint. If no
   built-in case does (for example a control mode no case uses), add a test
   that edits the case first, e.g. `case.bat_data["control_variable"] = "Q"`.
2. A numeric test where the new constraint is active (binding) in the
   solution, so a wrong coefficient changes the answer.

Do not loosen a tolerance to make a test pass. Find the difference instead
(see Troubleshooting).

### Step 7: Run the checks

Pyomo tests need `ipopt` on `PATH`. `--no-cov` avoids the coverage threshold
failure on partial runs. All tests in both CVXPY test folders are marked
`slow`; they still run when you name the folder.

```bash
# Fast inner loop: structure only (names, keys, sizes)
uv run pytest tests/cvxpy_models tests/cvxpy_models_performance -k structure --no-cov -q

# Full parity (several minutes)
uv run pytest tests/cvxpy_models tests/cvxpy_models_performance tests/test_battery_dynamics.py tests/test_model_factory_parity.py --no-cov -q

# Snapshot regressions (Pyomo and cvxpy wrappers)
uv run pytest tests/test_integration_snapshots.py --no-cov -q

# Lint and types
uv run ruff check src/distopf/pyomo_models src/distopf/cvxpy_models src/distopf/cvxpy_models_performance
uv run mypy src/distopf/cvxpy_models src/distopf/cvxpy_models_performance
```

If a snapshot test fails because the formulation changed on purpose, update
`tests/integration_references.json` deliberately and say so in the commit
message. Never regenerate snapshots to silence an unexplained failure.

### Step 8: Quick manual parity check (optional, for debugging)

```python
import distopf as opf
from distopf import pyomo_models, cvxpy_models, cvxpy_models_performance as perf
import pyomo.environ as pyo

case = opf.create_case(opf.CASES_DIR / "csv" / "ieee123_bat")
kw = dict(circular_constraints=True)
pm = pyomo_models.create_lindist_model(case, **kw)
sm = cvxpy_models.create_lindist_model(case, **kw)
vm = perf.create_lindist_model(case, **kw)

pyo_names = {c.local_name for c in pm.component_objects(pyo.Constraint, active=True)}
print("missing in scalar:", pyo_names - set(sm.constraint_names))
print("extra in scalar:  ", set(sm.constraint_names) - pyo_names)
print("missing in perf:  ", set(sm.constraint_names) - set(vm.constraint_names))
name = "battery_q_limits"
print(len(getattr(pm, name)), len(getattr(sm, name)), len(vm.battery_q_limits.rows) * len(vm.time_set))
```

## Done checklist

- [ ] Pyomo, scalar and vectorized all have the change, with identical
      constraint names, variable names and index sets.
- [ ] Function names match across the three files.
- [ ] Skip conditions (`pyo.Constraint.Skip` / `SKIP` / row selection) select
      the same rows.
- [ ] When devices exist but no row qualifies, the constraint name is still
      registered in all three.
- [ ] Validation is shared, not copied.
- [ ] Factory device lists, `BUILDER_OPTIONS`, `ModelConfig`, result maps,
      wrappers and `__init__` exports updated as needed (Step 5 table).
- [ ] A test exercises the new rows and a test makes them bind.
- [ ] Structure and full parity tests pass; ruff clean.
- [ ] `cvxpy_models_performance/readme.md` variable table and
      `cvxpy_models/todo.md` updated if relevant.

## Accepted differences (do not "fix" these)

These are known and already handled by test tolerances. See
`src/distopf/cvxpy_models/todo.md` for details.

- Violation penalties: Pyomo uses a smooth `max(0, x)` approximation, CVXPY
  uses exact `cp.pos`. Small objective differences are expected.
- Dual signs can differ from Pyomo/IPOPT by a global sign. Ranged constraints
  report `dual(lower) - dual(upper)`. Mixed-integer models have no duals.
- Some objectives on `ieee123_30der` have non-unique optima: objectives agree,
  flows or `soc` may differ. Those tests compare objectives only.
- IPOPT lets nonnegative slacks go about `-1e-8` negative; slack tests use a
  looser objective tolerance.
- Exact (non-relaxed) BranchFlow in CVXPY needs `cyipopt` (`distopf[nlp]`);
  without it the test is skipped. Mixed-integer NLP is Pyomo only.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `set(sm.constraint_names) != pyomo names` | Constraint added in one package only, or a typo in the name string, or the provider's `add_constraints` does not call it in one package | Compare the `add_constraints` methods side by side |
| Name missing only when a case has no devices of that kind | The vectorized code returned early without registering the name | Use `add_constraint_on_rows` or `add_constraint(m, name, [], [])` for the empty case |
| Keys differ for one constraint | Different skip condition, or index sets in a different order (`(bat_phase_set, time_set)` vs `(bat_set, time_set)`) | Copy the Pyomo index sets and skip condition exactly |
| Vectorized `rows` differ from scalar keys | `rows` passed in a different order than the expression rows, or keys include time | Pass the keys from `select_rows`, without time |
| `TypeError: Unknown model option(s)` from Pyomo | New option not in `BUILDER_OPTIONS` (or extension `extra_options`) | Add it |
| Option ignored in vectorized model | Option not a `ModelConfig` field, so the provider reads a default | Add the field |
| Objective differs, structure equal | Coefficient, sign or units differ; or a parameter converted to the wrong array row order | Print the parameter array next to the scalar dict for one key; check `IndexSet.pos` alignment |
| Numeric mismatch only for `n_steps > 1` | Time-coupled term (e.g. `soc[t-1]`) wrong at the first step | Check the start-step branch in all three |
| CVXPY `DCPError` | Non-convex expression in a convex model (e.g. product of two variables) | Rewrite convexly; only exact BranchFlow may be non-DCP (DNLP) |
