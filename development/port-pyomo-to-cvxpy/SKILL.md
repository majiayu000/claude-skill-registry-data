---
name: port-pyomo-to-cvxpy
description: 'Translate distopf.pyomo_models code (sets, params, vars, rule-based constraints, objectives, device providers) into the 1:1 scalar CVXPY mirror distopf.cvxpy_models. Use when: porting a Pyomo constraint, variable, parameter, provider or objective to cvxpy_models; a tests/cvxpy_models parity test fails; you need the Pyomo-to-CVXPY translation table. Part of the model-parity workflow.'
argument-hint: 'Name the Pyomo function or file to port, e.g. "add_battery_q_limits in pyomo_models/devices/battery.py"'
---

# Port Pyomo model code to `cvxpy_models` (scalar CVXPY)

`src/distopf/cvxpy_models/` is a line-for-line mirror of
`src/distopf/pyomo_models/`. Each Pyomo file has a CVXPY file with the same
path, the same function names, the same constraint names and the same index
tuples. The container in `cvxpy_models/common/model.py` imitates the Pyomo
idioms so the code can stay almost identical.

Start from the overall checklist in [model-parity](../model-parity/SKILL.md).
After this port, continue with [vectorize-cvxpy-model](../vectorize-cvxpy-model/SKILL.md).

## Rules

1. **Same names.** Function names, constraint name strings and variable
   attribute names are copied exactly from Pyomo. In Pyomo the constraint name
   is the attribute name (`m.battery_q_limits = pyo.Constraint(...)`); in CVXPY
   it is the string passed to `add_constraint(m, "battery_q_limits", ...)`.
2. **Same index sets, same order.** `pyo.Constraint(m.bat_phase_set, m.time_set, ...)`
   becomes `add_constraint(m, name, (m.bat_phase_set, m.time_set), rule)`.
   The rule receives the same arguments in the same order.
3. **Same skip conditions.** Every `return pyo.Constraint.Skip` becomes
   `return SKIP` under the identical `if`.
4. **Same call order** inside each provider's `add_constraints`, including the
   `if config.equality_only: return` early exit and option branches.
5. **Do not copy shared code.** Import validators, parsers and pure helpers from
   `pyomo_models` (see list below). Only code that creates Pyomo components is
   rewritten.
6. **Do not change the math.** If you think the Pyomo math is wrong, fix it in
   Pyomo first (and in both CVXPY packages), or record it in
   `src/distopf/cvxpy_models/todo.md` under "Pyomo bugs found". Never let the
   packages silently disagree.

## Imports

```python
import cvxpy as cp  # only if you need cp.* functions or cp.Parameter

from distopf.cvxpy_models.common.model import (
    SKIP,
    CvxModel,
    IndexSet,
    ParamDict,
    VarDict,
    add_constraint,
    esum,
    index_product,
)
# shared, never copied:
from distopf.pyomo_models.common.data import parse_phases
from distopf.pyomo_models.common.device_data import NetworkContext, cell_text, cell_opt_float
from distopf.pyomo_models.common.model_types import ControlVariable
from distopf.pyomo_models.devices.<device> import validate_<device>_data, _some_pure_helper
```

Import only what you use (ruff flags unused imports).

## Translation table

| Pyomo (`pyomo_models`) | Scalar CVXPY (`cvxpy_models`) |
|------------------------|-------------------------------|
| `import pyomo.environ as pyo` | `from distopf.cvxpy_models.common.model import ...` |
| `m = pyo.ConcreteModel()` | `m = CvxModel()` (done by the factory) |
| `m.s = pyo.Set(initialize=items)` | `m.s = IndexSet(items, dimen=1)` |
| `m.s = pyo.Set(initialize=pairs, dimen=2)` | `m.s = IndexSet(pairs, dimen=2)` |
| `pyo.Param(S, T, initialize=data, default=0.0)` | `ParamDict(data, default=0.0)` (keys are the full tuples, e.g. `(bus, ph, t)`) |
| `pyo.Param(S, initialize=data)` (no default) | `ParamDict(data)` (missing key raises `KeyError`, like Pyomo) |
| `pyo.Param(..., within=pyo.Any)` or `within=pyo.Boolean` | `ParamDict(data, default=...)` with the same values |
| `pyo.Param(..., mutable=True)` changed **after** build and used in constraints (e.g. current angles `d`) | `cp.Parameter(value=...)` per key (see `cvxpy_models/network/bfm.py`, `cos_d`, `sin_d`) |
| `pyo.Param(..., mutable=True)` never changed after build | `ParamDict` |
| `pyo.value(m.param[k])` | `m.param[k]` (already a float) |
| `pyo.Var(S, T, initialize=0)` | `VarDict(index_product(S, T), initialize=0.0)` |
| `pyo.Var(S, T, domain=pyo.NonNegativeReals)` | `VarDict(index_product(S, T), nonneg=True)` |
| `pyo.Var(S, T, domain=pyo.Binary)` | `VarDict(index_product(S, T), boolean=True)` |
| `pyo.Var(S, T, domain=pyo.Reals)` | `VarDict(index_product(S, T))` |
| `initialize=callable` | `initialize=callable` (called with the flattened key) |
| `m.x[k].value` | `m.x[k].value` |
| `k in m.x` | `k in m.x` |
| `m.c = pyo.Constraint(S, T, rule=r)` | `add_constraint(m, "c", (S, T), r)` |
| `pyo.Constraint(rule=r)` (no index) | `add_constraint(m, "c", (), r)` (rule gets only `m`) |
| `return pyo.Constraint.Skip` | `return SKIP` |
| `return (lo, expr, hi)` (either bound may be `None`) | `return (lo, expr, hi)` (stored as two constraints) |
| `return expr == rhs` / `<=` / `>=` | same |
| `pyo.quicksum(terms)` or `sum(terms)` | `sum(terms)` or `esum(terms)` |
| `x ** 2` | `x ** 2` (convex only if `x` is affine and the term is minimized or on the small side of `<=`) |
| `0.5 * (pyo.sqrt(x**2 + 1e-8) + x)` (smooth `max(0, x)` in penalties; Pyomo applies the `0.5` once to the summed penalty) | `cp.pos(x)` (accepted difference, see model-parity) |
| `pyo.cos(d)`, `pyo.sin(d)` of a mutable param | `cp.Parameter` holding the cosine and sine |
| `m.del_component("c")` | `m.del_component("c")` (then `add_constraint` again) |
| `m.component_objects(pyo.Constraint)` | `m.constraint_names` |
| `m.component_objects(pyo.Var)` | `m.var_names` |
| `pyo.Objective(expr=..., sense=pyo.minimize)` | `set_objective(m, rule)` in `cvxpy_models/common/objectives.py` |

Notes:

- `add_constraint` raises `ValueError` if the name already exists. Use one
  name per constraint, exactly like Pyomo.
- A rule that returns a Python `True` is dropped; a Python `False` raises
  `ValueError` ("trivially infeasible"). This happens when an expression has no
  variables, e.g. `0 <= 0`. Return `SKIP` explicitly in that case if Pyomo
  skips it too.
- If every index is skipped, the name is still registered with zero entries.
  Pyomo does the same. Do not add an early `return` that skips the
  `add_constraint` call; that changes the constraint name set.
- When a key has one element, `add_constraint` stores it unwrapped (`k`, not
  `(k,)`), the same as Pyomo.

## Worked example 1: equality with skip (load CVR)

Pyomo (`pyomo_models/devices/load.py`):

```python
def cvr_p_rule(model, bus, phase, time):
    if free_boundary_loads and bus in model.boundary_out_set:
        return pyo.Constraint.Skip
    nominal = model.p_load_nom[bus, phase, time]
    return model.p_load[bus, phase, time] == nominal * (
        1 + model.cvr_p[bus, phase] / 2 * (model.v2[bus, phase, time] - 1)
    )

model.cvr_p_load = pyo.Constraint(model.bus_phase_set, model.time_set, rule=cvr_p_rule)
```

Scalar CVXPY (`cvxpy_models/devices/load.py`): only three lines change.

```python
def cvr_p_rule(model, bus, phase, time):
    if free_boundary_loads and bus in model.boundary_out_set:
        return SKIP                                                    # changed
    nominal = model.p_load_nom[bus, phase, time]
    return model.p_load[bus, phase, time] == nominal * (
        1 + model.cvr_p[bus, phase] / 2 * (model.v2[bus, phase, time] - 1)
    )

add_constraint(model, "cvr_p_load", (model.bus_phase_set, model.time_set), cvr_p_rule)  # changed
```

## Worked example 2: ranged constraint, control-mode skip, shared helper

Pyomo (`pyomo_models/devices/battery.py`):

```python
def add_battery_q_limits(m):
    def rule(m, _id, ph, t):
        control = m.bat_control_type[_id]
        if control == ControlVariable.NONE:
            return pyo.Constraint.Skip
        lo = pyo.value(m.q_bat_min[_id, ph])
        hi = pyo.value(m.q_bat_max[_id, ph])
        if control == ControlVariable.Q:
            lo, hi = _q_range_with_fixed_p(
                pyo.value(m.s_bat_rated[_id, ph]), pyo.value(m.p_bat_nom[_id, ph, t]), lo, hi
            )
        return (lo, m.q_bat[_id, ph, t], hi)

    m.battery_q_limits = pyo.Constraint(m.bat_phase_set, m.time_set, rule=rule)
```

Scalar CVXPY (`cvxpy_models/devices/battery.py`). `_q_range_with_fixed_p` is
imported from `distopf.pyomo_models.devices.battery`, not rewritten; the
`pyo.value(...)` wrappers are dropped.

```python
def add_battery_q_limits(m: CvxModel) -> None:
    def rule(m, _id, ph, t):
        control = m.bat_control_type[_id]
        if control == ControlVariable.NONE:
            return SKIP
        lo = m.q_bat_min[_id, ph]
        hi = m.q_bat_max[_id, ph]
        if control == ControlVariable.Q:
            lo, hi = _q_range_with_fixed_p(m.s_bat_rated[_id, ph], m.p_bat_nom[_id, ph, t], lo, hi)
        return (lo, m.q_bat[_id, ph, t], hi)

    add_constraint(m, "battery_q_limits", (m.bat_phase_set, m.time_set), rule)
```

## Worked example 3: variables and parameters in `create_components`

Pyomo:

```python
model.bat_set = pyo.Set(initialize=list(bus_by_device))
model.bat_phase_set = pyo.Set(initialize=ports, dimen=2)
model.p_charge = pyo.Var(model.bat_set, model.time_set, initialize=0)
model.p_bat = pyo.Var(model.bat_phase_set, model.time_set, initialize=0)
model.soc = pyo.Var(model.bat_set, model.time_set, initialize=0.5)
```

Scalar CVXPY:

```python
model.bat_set = IndexSet(list(bus_by_device), dimen=1)
model.bat_phase_set = IndexSet(ports, dimen=2)
device_keys = index_product(model.bat_set, model.time_set)
port_keys = index_product(model.bat_phase_set, model.time_set)
model.p_charge = VarDict(device_keys, initialize=0.0)
model.p_bat = VarDict(port_keys, initialize=0.0)
model.soc = VarDict(device_keys, initialize=0.5)
```

Assigning a `VarDict` to the model registers its name in `m.var_names`
automatically. Plain dicts and `ParamDict` are not registered as variables.

## Device providers

A provider has the same four methods in both packages:

```python
class XProvider:
    name = "x"                       # same string as Pyomo

    def create_components(self, model, case, config): ...   # sets, params, VarDicts
    def active_power_injection(self, model, bus, phase, time): ...   # scalar expr or 0
    def reactive_power_injection(self, model, bus, phase, time): ...
    def add_constraints(self, model, config): ...
```

- Read options with `getattr(config, "option_name", default)`, exactly as the
  Pyomo provider does. The scalar factory accepts any keyword, so no option
  list needs updating here (Pyomo's `BUILDER_OPTIONS` does).
- Add a new provider to `_standard_devices()` in `cvxpy_models/common/factory.py`
  at the same position it has in the Pyomo device lists.
- If a Pyomo provider only creates plain Python data and reads variables by
  `model.v2[bus, phase, time]` (no `pyo.` calls), the scalar factory may import
  and reuse it directly, as it does for `LineChargingProvider` and
  `TransformerShuntProvider`.
- Device-owned variables (keyed by `(device, phase, t)` or `(device, t)`) need
  their device-to-bus attribute in the device-bus map in
  `cvxpy_models/common/results.py` (look for `"p_bat": "bat_bus_by_device"`).

## Objectives

- Same function name and signature as Pyomo (`*_objective_rule(model)` and the
  `add_*` helpers) in `cvxpy_models/common/objectives.py`.
- Build the expression with the same loops. Keep it DCP: minimize convex
  expressions (sums of `x ** 2`, `cp.pos`, affine terms).
- Violation penalties use `cp.pos(x)`; Pyomo uses a smooth approximation.
  That difference is accepted.

## Non-convex (exact BranchFlow) code

Exact BranchFlow (`linear=False`, `socp_relaxation=False`) has products of
variables. CVXPY solves it as a DNLP with IPOPT (`cyipopt`, extra
`distopf[nlp]`). Write those terms the way the existing
`cvxpy_models/network/bfm_constraints.py` does and check
`build_problem(m).is_dnlp()` in a test (see `test_exact_branchflow_is_dnlp`
in `tests/cvxpy_models/test_cvxpy_parity.py`; `build_problem` is in
`cvxpy_models/common/solvers.py`). Everything else must stay DCP; check with
`build_problem(m).is_dcp()` after `set_objective`.

## Verify

```bash
# structure: names, keys, sizes vs Pyomo
uv run pytest tests/cvxpy_models -k structure --no-cov -q
# numbers vs Pyomo (needs ipopt on PATH; slow)
uv run pytest tests/cvxpy_models --no-cov -q
uv run ruff check src/distopf/cvxpy_models
```

Add a test to `tests/cvxpy_models/test_cvxpy_parity.py` or
`test_cvxpy_parity_extended.py` if no existing case creates rows for your
constraint or makes it bind. Copy the `load`, `assert_frames_close` and
`pyomo_constraint_keys` helpers already in `test_cvxpy_parity.py`.
