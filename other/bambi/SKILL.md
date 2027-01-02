---
name: bambi
description: Bambi, formula models on PyMC. Use when you fit a regression or mixed model with an R-style formula in Python, or port Bambi code written for PyMC 5, InferenceData or the pps argument.
license: CC0-1.0
metadata:
  package: pypi:bambi
  version: "0.22.0"
  checked: "2026-12-23"
  example: ran
---

Bambi 0.18.0 and later need PyMC 6 and Python 3.12, so upgrade them together. `fit` and `predict` return an xarray `DataTree`; `predict` edits its input and returns nothing unless you pass `inplace=False`.

Use `kind="response"` for new observations and `kind="response_params"` for parameters such as the mean. In `bmb.interpret`, `target="mean"` is the default, and naming the response variable gives posterior predictive results; there is no `pps` argument. Predicting for a group that was not in the fit raises an error unless you pass `sample_new_groups=True`, which works with a warning that a later version will do this by itself. Pass sampler settings as `nuts={"target_accept": 0.95}`. `interpret` plots return seaborn objects today, with a warning that they will become matplotlib figures. Sampling uses several processes, so a script on macOS or Windows needs an `if __name__ == "__main__":` guard or `cores=1`.

```python
import numpy as np, pandas as pd, bambi as bmb
rng = np.random.default_rng(0)
df = pd.DataFrame({"x": rng.normal(size=120), "site": rng.choice(list("abcd"), 120)})
df["y"] = rng.poisson(np.exp(0.5 + 0.4 * df.x))
model = bmb.Model("y ~ x + (1|site)", df, family="poisson")
dt = model.fit(random_seed=1, cores=1, nuts={"target_accept": 0.95})
new = pd.DataFrame({"x": [0.0, 1.0], "site": ["a", "b"]})
pred = model.predict(dt, data=new, kind="response", inplace=False)
print(pred["posterior_predictive"]["y"].shape)
print(bmb.interpret.comparisons(model, dt, contrast="x").summary)
```

Install with `pip install bambi`.

Docs: https://bambinos.github.io/bambi/
