---
name: vectorize-cvxpy-model
description: 'Translate scalar distopf.cvxpy_models code (VarDict, ParamDict, rule-based add_constraint) into the vectorized distopf.cvxpy_models_performance package (cp.Variable arrays, NumPy parameters, sparse matrices, ConstraintRecord rows). Use when: porting a constraint, variable, parameter, provider, objective or extension to cvxpy_models_performance; a tests/cvxpy_models_performance parity test fails; you need the scalar-to-vectorized translation table. Part of the model-parity workflow.'
argument-hint: 'Name the scalar function or file to vectorize, e.g. "add_battery_q_limits in cvxpy_models/devices/battery.py"'
---

# Vectorize scalar CVXPY code into `cvxpy_models_performance`

`src/distopf/cvxpy_models_performance/` builds the same model as
`src/distopf/cvxpy_models/`, with the same file layout, function names,
constraint names and result tables. The difference is that every quantity is
one array, and every constraint is one expression over all rows and all time
steps.

Start from [model-parity](../model-parity/SKILL.md). Port to the scalar package
first with [port-pyomo-to-cvxpy](../port-pyomo-to-cvxpy/SKILL.md); the scalar
version is the specification you vectorize. Also read
`src/distopf/cvxpy_models_performance/readme.md` (variables table, how to add
constraints and objectives).

## Rules

1. **Same names as scalar.** Function names, constraint name strings,
   variable names and provider `name` strings are copied exactly.
2. **Same rows.** The `rows` passed to `add_constraint` are the scalar keys
   without the trailing time element, in the same order as the expression's
   first axis. The structure test compares these sets.
3. **Always register the name.** Even when no row qualifies, register an empty
   constraint (`add_constraint_on_rows` does this, or
   `add_constraint(m, name, [], [])`). Never `return` before registering.
4. **One expression for all time steps.** Time is the last axis. Avoid Python
   loops over time or rows when building CVXPY expressions. Loops over rows are
   fine for building NumPy parameter arrays.
5. **Parameters are NumPy arrays aligned with an `IndexSet`.** Row `i` of a
   parameter belongs to `index_set[i]`; `index_set.pos[key]` gives `i`.
6. **Reuse parsing.** Build parameters by calling the scalar package's
   `create_*_parameters` (or the Pyomo provider for providers the scalar
   package does not copy), then convert the dicts to arrays. Do not re-parse
   case data or repeat validation.

## Imports

```python
import cvxpy as cp
import numpy as np

from distopf.cvxpy_models_performance.common.model import (
    CvxModel,
    IndexSet,
    add_constraint,
    add_constraint_on_rows,
    add_ranged_constraint,
    column,
    select_rows,
    sparse,
)
from distopf.cvxpy_models_performance.common.registry import port_to_bus_matrix
# reused builders and helpers:
from distopf.cvxpy_models.devices.<device> import create_<device>_parameters as _scalar_parameters
from distopf.pyomo_models.devices.<device> import validate_<device>_data, _some_pure_helper
```

## Translation table

| Scalar (`cvxpy_models`) | Vectorized (`cvxpy_models_performance`) |
|-------------------------|-----------------------------------------|
| `IndexSet(items, dimen=2)` | `IndexSet(items)` (no `dimen`; has `.pos` and `.indices(keys)`) |
| `VarDict(index_product(S, T), initialize=0.0)` | `model.add_var("name", S, value=0.0)` -> shape `(len(S), n_steps)` |
| `VarDict(..., nonneg=True)` / `boolean=True` | `model.add_var("name", S, nonneg=True)` / `boolean=True` |
| variable with no time index | `model.add_var("name", S, time=False)` |
| variable with two non-time axes (e.g. regulator tap) | `model.add_var("u_reg", S1, S2)` -> `(len(S1), len(S2), n_steps)` |
| `m.x[key, t]` | `m.x[S.pos[key], j]` where `j = m.time_set.pos[t]` (rarely needed) |
| `ParamDict({(k, t): v})` | NumPy array `(len(S), n_steps)` |
| `ParamDict({k: v})` | NumPy array `(len(S),)`; use `column(p)` -> `(n, 1)` to broadcast over time |
| per-device value used on port rows | `p_device[m.<dev>_port_device]` (index array from port to device row) |
| `rule` with `if ...: return SKIP` | `select_rows(S, (condition for key in S))` then `add_constraint_on_rows` |
| `return lhs == rhs` | `add_constraint(m, name, lhs == rhs, rows)` |
| `return (lo, expr, hi)` | `add_ranged_constraint(m, name, lo, expr, hi, rows)` (`lo`/`hi` scalar, `(n,1)` or `(n, n_steps)`, or `None`) |
| `a * x` (scalar times scalar) | `cp.multiply(a, x)` for elementwise; `@` only for matrix products |
| `x ** 2` | `cp.square(x)` |
| `sum(x[k, t] for k in group)` | sparse matrix product `M @ x` (build `M` with `sparse(rows, cols, vals, shape)`) or `np.bincount` for parameters |
| `sum` over everything | `cp.sum(expr)` |
| `m.soc[d, t - 1]` (previous step) | `cp.hstack([column(start), m.soc[:, :-1]])` |
| `cp.pos(x)` per element | `cp.pos(x)` on the whole array |
| injection `-m.p_load[bus, ph, t]` (per bus-phase) | injection returns a `(n_bus_phase, n_steps)` expression, or `0` |
| device injection summed onto buses | `model.<dev>_bus_matrix @ model.p_<dev>` with `port_to_bus_matrix` |
| `getattr(config, "opt", default)` | `config.opt` (`ModelConfig` field) |
| `m.x[k].value` | `m.x.value[row, j]` or `m.at("x", key, t)` |
| `var.value = ...` warm start | `m.set_values("x", array)` |

## Worked example 1: parameters (call the scalar builder, then convert)

From `cvxpy_models_performance/devices/load.py`:

```python
from distopf.cvxpy_models.devices.load import create_load_parameters as _scalar_params

def create_load_parameters(model, case):
    _scalar_params(model, case)                 # validation + schedules, shared
    times = list(model.time_set)
    n_bp, n_t = len(model.bus_phase_set), len(times)
    p_nom = np.zeros((n_bp, n_t))
    cvr_p = np.zeros(n_bp)
    for i, (bus, phase) in enumerate(model.bus_phase_set):   # row i <-> bus_phase_set[i]
        cvr_p[i] = model.cvr_p[bus, phase]
        for j, time in enumerate(times):
            p_nom[i, j] = model.p_load_nom[bus, phase, time]
    model.p_load_nom = p_nom                    # overwrite the dict with the array
    model.cvr_p = cvr_p
```

For a device with ports, follow `create_battery_parameters` in
`cvxpy_models_performance/devices/battery.py`: `per_device(name)`,
`per_port(name)`, `per_port_time(name)` helpers and a `bat_port_device`
index array mapping each port row to its device row.

## Worked example 2: equality with skip (load CVR)

Scalar: `return SKIP` for OUT-boundary buses, otherwise
`p_load == nominal * (1 + cvr/2 * (v2 - 1))` for every `(bus, ph, t)`.

Vectorized:

```python
def add_cvr_load_constraints(model, free_boundary_loads=False):
    keep = np.ones(len(model.bus_phase_set), dtype=bool)
    if free_boundary_loads:
        keep = np.array([bus not in model.boundary_out_set for bus, _ in model.bus_phase_set])
    rows = np.flatnonzero(keep)
    keys = [model.bus_phase_set[i] for i in rows]        # scalar keys without time
    v2 = model.v2[rows, :]
    add_constraint(
        model,
        "cvr_p_load",
        model.p_load[rows, :]
        == cp.multiply(model.p_load_nom[rows, :], 1 + cp.multiply(column(model.cvr_p[rows]) / 2, v2 - 1)),
        keys,
    )
```

## Worked example 3: ranged constraint with a control-mode filter

Scalar `add_battery_q_limits`: skip ports whose device has control `NONE`;
bounds `q_bat_min`/`q_bat_max`; in `Q` mode the bounds come from
`_q_range_with_fixed_p(s, p_nom[t], lo, hi)` and so depend on time.

Vectorized (`cvxpy_models_performance/devices/battery.py`):

```python
def _ports(m, predicate):
    return select_rows(m.bat_phase_set, (predicate(m.bat_control_type[d]) for d in m.bat_port_device))

def add_battery_q_limits(m):
    rows, keys = _ports(m, lambda ctrl: ctrl != ControlVariable.NONE)
    if len(rows) == 0:
        add_constraint(m, "battery_q_limits", [], [])     # still register the name
        return
    n_t = m.p_bat_nom.shape[1]
    lo = np.tile(column(m.q_bat_min[rows]), (1, n_t))       # (n_rows, n_steps) bounds
    hi = np.tile(column(m.q_bat_max[rows]), (1, n_t))
    for k, port in enumerate(rows):                          # loop builds NumPy data only
        if m.bat_control_type[m.bat_port_device[port]] == ControlVariable.Q:
            for j in range(n_t):
                lo[k, j], hi[k, j] = _q_range_with_fixed_p(
                    m.s_bat_rated[port], m.p_bat_nom[port, j], lo[k, j], hi[k, j]
                )
    add_ranged_constraint(m, "battery_q_limits", lo, m.q_bat[rows, :], hi, keys)
```

When the expression is the same for all selected rows, prefer
`add_constraint_on_rows`, which handles the empty case for you:

```python
add_constraint_on_rows(
    m,
    "battery_constant_q_bat",
    _ports(m, lambda ctrl: ctrl in (ControlVariable.NONE, ControlVariable.P)),
    lambda r: m.q_bat[r, :] == m.q_bat_nom[r, :],
)
```

## Worked example 4: time coupling (SOC dynamics)

Scalar: `soc0 = start_soc[d]` at the first step, otherwise `soc[d, t - 1]`.

Vectorized:

```python
start = column(m.start_soc)                    # (n_dev, 1)
previous = start
if m.soc.shape[1] > 1:
    previous = cp.hstack([start, m.soc[:, :-1]])  # (n_dev, n_steps)
add_constraint(
    m,
    "storage",
    cp.multiply(column(m.energy_capacity), m.soc - previous)
    == cp.multiply(column(m.charge_efficiency) * m.delta_t, m.p_charge)
    - cp.multiply(m.delta_t / column(m.discharge_efficiency), m.p_discharge),
    list(m.bat_set),
)
```

Test this with `n_steps > 1`; the first step is where mistakes hide.

## Worked example 5: device value broadcast to its ports

Scalar `net_discharge`: `p_bat[d, ph, t] == (p_discharge[d, t] - p_charge[d, t]) / n_phases[d]`.

Vectorized: index device arrays by the port-to-device map.

```python
device_rows = m.bat_port_device                          # (n_ports,) ints
net = m.p_discharge[device_rows, :] - m.p_charge[device_rows, :]
add_constraint(
    m, "net_discharge",
    m.p_bat == cp.multiply(column(1.0 / m.battery_n_phases[device_rows]), net),
    list(m.bat_phase_set),
)
```

The reverse direction (sum ports into devices) uses a sparse matrix or, for
parameters, `np.bincount(m.bat_port_device, weights=..., minlength=n_dev)`
(see `add_battery_power_limits`).

## Device providers

```python
class XProvider:
    name = "x"                                       # same string as scalar

    def create_components(self, model, case, config):
        # sets, then create_x_parameters(model, case), then model.add_var(...)
        model.x_bus_matrix = port_to_bus_matrix(
            model, ports, lambda port: bus_of[port[0]], lambda port: port[1]
        )

    def active_power_injection(self, model):         # no bus/phase/time arguments
        if len(model.x_phase_set) == 0:
            return 0
        return model.x_bus_matrix @ model.p_x        # (n_bus_phase, n_steps)

    def reactive_power_injection(self, model): ...

    def add_constraints(self, model, config):
        if len(model.x_set) == 0:
            return            # OK here only if the scalar provider also adds no constraints when empty
        ...
```

- Check the empty-case early return against the scalar provider. If the scalar
  provider registers constraint names for an empty device table, the
  vectorized one must too.
- Add the provider to `_standard_devices()` in
  `cvxpy_models_performance/common/factory.py`, same position as scalar.
- Extensions use `create_extended_lindist_model(case, XProvider(), ...)`
  (see `extensions/mpssd/factory.py`).

## Other touch points

- **New build option:** add a field with the same default as Pyomo to
  `ModelConfig` in `common/config.py`. Read it as `config.option_name`.
  Options that are not fields go to `config.options` and are still readable as
  attributes, but only extension-specific settings belong there.
- **New device variable:** add `"var_name": "<dev>_bus_by_device"` to
  `_DEVICE_BUS_MAP` in `common/results.py`; zone-indexed variables go in
  `_ZONE_VARS`. Add a row to the "Variables" table in `readme.md`.
- **New objective:** write a plain function `name(model)` returning a CVXPY
  expression in `common/objectives.py`, then add the scalar/Pyomo name as an
  alias in the "Backward-compatible names" block at the bottom
  (`loss_objective_rule = loss`). Export both in `__init__.py` if the scalar
  package exports the rule. Use `cp.sum`, `cp.square`, `cp.multiply`, `cp.pos`.
- **run_opf path:** `wrappers/cvxpy_wrapper.py` pops known options from
  `kwargs` before calling the factory; pass new options through there.

## Common mistakes

| Mistake | Effect | Fix |
|---------|--------|-----|
| `a * x` where both are arrays | Matrix product or shape error | `cp.multiply(a, x)` |
| `(n,)` parameter times `(n, T)` variable | Broadcast error or wrong axis | `column(p)` |
| `rows` include time or are in a different order than the expression | Structure test fails; duals mislabeled | Pass `keys` from `select_rows` |
| Early `return` with no rows | Constraint name missing for some cases | `add_constraint_on_rows` or register `[]` |
| Re-parsing `case.*_data` | Duplicate validation; drift from Pyomo | Call the scalar builder, convert to arrays |
| Python loop creating one CVXPY constraint per row or per time step | Slow; `test_far_fewer_cvxpy_objects` fails | Build one array expression |
| Indexing a parameter dict after it was converted to an array | `IndexError` or wrong values | Convert after all dict reads are done |

Exception to the "no loops" rule: the PSD (SDP) constraints are built per
branch and time step because block sizes differ. That code is CVXPY-only.

## Verify

```bash
# structure vs scalar (names, rows, sizes)
uv run pytest tests/cvxpy_models_performance -k structure --no-cov -q
# numbers vs scalar (slow)
uv run pytest tests/cvxpy_models_performance --no-cov -q
# all three families at once, where relevant
uv run pytest tests/test_battery_dynamics.py --no-cov -q
uv run ruff check src/distopf/cvxpy_models_performance
uv run mypy src/distopf/cvxpy_models_performance
```

Add tests in `tests/cvxpy_models_performance/test_devices_parity.py` (copy the
`pair` and `run` helpers there) when no existing case creates rows for your
constraint or makes it bind. For a constraint that needs special data, edit
the case in the test (see `test_line_charging_matches_scalar`).
