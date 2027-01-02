---
name: pastas
description: Pastas, Python time-series models of groundwater heads. Use when explaining or simulating a well hydrograph from rain, evaporation or pumping, or when moving a pastas 1.x script to 2.0.
license: CC0-1.0
metadata:
  package: pypi:pastas
  version: "2.0.1"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install pastas` (Python 3.11 to 3.15). Since 2.0 every component takes the model as its first argument and attaches itself, so there is no add step.

```python
import pastas as ps

ml = ps.Model(head, name="well1")        # head, prec, evap: pandas Series
ps.RechargeModel(ml, prec, evap, rfunc=ps.Exponential(), name="recharge")
ps.ArNoiseModel(ml)                      # optional
ml.solve(tmin="2012", tmax="2018", report=False)
print(ml.stats.evp(), ml.stats.nse(tmin="2018", tmax="2020"))
sim = ml.simulate(tmax="2020-12-31")
```

`ml.add_stressmodel()` and `ml.add_noisemodel()` still work with a warning and go away in 2.4. Models have no noise model unless you add one (since 1.5), and parameter standard errors need one to be trusted.

A second `ml.solve()` reuses the settings of the first; pass `reset_settings=True` for the defaults. Solvers live in `ps.solver` as `LeastSquares`, `Lmfit` and `Emcee`. Pass `WellModel`, `StepModel`, `LinearTrend` and `TarsoModel` arguments by keyword, because their order changed. Global switches are in `ps.options`. Solve models saved by 1.x again before simulating with them.

Docs: https://pastas.readthedocs.io
