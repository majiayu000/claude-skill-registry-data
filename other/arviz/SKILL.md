---
name: arviz
description: ArviZ 1.x, diagnostics, summaries and plots for Bayesian models. Use when you summarise posterior draws, compare models with LOO, or port code that uses InferenceData, hdi_prob, plot_posterior or waic.
license: CC0-1.0
metadata:
  package: pypi:arviz
  version: "1.4.0"
  checked: "2026-12-23"
  example: ran
---

A plain `pip install arviz` brings no plotting library and no netCDF reader, so name them as extras.

Intervals default to 89% equal-tailed. For the old 94% highest-density interval pass `ci_prob=0.94, ci_kind="hdi"`, or set `az.rcParams["stats.ci_prob"]` and `["stats.ci_kind"]`. `az.hdi` takes `prob`. Data are xarray `DataTree` objects: save with `dt.to_netcdf()`, merge with `dt.update()`, and use `dt["posterior"].dataset` where a `Dataset` is required.

`plot_trace_dist` draws the old `plot_trace` figure, `plot_dist` covers `plot_posterior`, and `plot_ppc_dist` covers `plot_ppc`. `az.waic` is gone; use `az.loo`. `az.from_dict` takes one nested dict, `{"posterior": {...}}`.

```python
# pip install "arviz[matplotlib,h5netcdf]"
import arviz as az
dt = az.load_arviz_data("centered_eight")
print(az.summary(dt, var_names=["mu", "tau"], ci_prob=0.94, ci_kind="hdi"))
print(az.hdi(dt, prob=0.94)["mu"].values)
print(az.loo(dt))
az.plot_trace_dist(dt, var_names=["mu", "tau"])
```

Docs: https://python.arviz.org/en/stable/user_guide/migration_guide.html
