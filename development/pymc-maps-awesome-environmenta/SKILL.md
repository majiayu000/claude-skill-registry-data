---
name: pymc
description: PyMC 6, probabilistic programming in Python. Use when you write, sample or predict from a PyMC model, or port PyMC 5 code that expects InferenceData, MutableData or the old sampler defaults.
license: CC0-1.0
metadata:
  package: pypi:pymc
  version: "6.5.1"
  checked: "2026-12-23"
  example: ran
---

`pm.sample` returns an xarray `DataTree`. Add groups with `dt.update(other)` where older code called `extend`, and take a group as a dataset with `dt["posterior"].dataset`. Use `pm.Data` for all data containers and `pm.compile` to compile a function.

nutpie is the default NUTS sampler when it is installed (extra `pymc[nutpie]`) and tunes for 400 steps; PyMC's own sampler tunes for 1000. Set `tune` yourself. In `sample_posterior_predictive`, `var_names` only chooses what is saved. Name variables to redraw in `sample_vars` and variables to reuse in `freeze_vars`. Two traps on a fresh install of 6.5.1: the default progress bar imports matplotlib, which pip does not bring, and a machine with `g++` but no Python headers stops at `Python.h: No such file`. Install the headers or set `PYTENSOR_FLAGS=cxx=`. PyMC's own sampler runs chains in separate processes, so a script on macOS or Windows needs an `if __name__ == "__main__":` guard or `cores=1`.

```python
# pip install pymc matplotlib
import numpy as np, pymc as pm, arviz as az
x = np.linspace(0, 1, 60)
y = np.random.default_rng(0).poisson(np.exp(1 + x))
with pm.Model():
    xd = pm.Data("x", x)
    b = pm.Normal("b", 0, 1, shape=2)
    pm.Poisson("y", pm.math.exp(b[0] + b[1] * xd), observed=y, shape=xd.shape)
    dt = pm.sample(tune=1000, cores=1, random_seed=1)
    pm.set_data({"x": np.array([1.1, 1.2])})
    pred = pm.sample_posterior_predictive(dt, predictions=True)
dt.update(pred)
print(az.summary(dt, var_names=["b"]))   # 89% equal-tailed intervals
```

Docs: https://www.pymc.io/projects/docs/en/stable/
