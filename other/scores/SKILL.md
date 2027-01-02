---
name: scores
description: scores, forecast verification metrics for xarray and pandas. Use when verifying gridded, station or ensemble forecasts with labelled dimensions, or computing threshold-weighted CRPS or KGE.
license: CC0-1.0
metadata:
  package: pypi:scores
  version: "2.7.0"
  checked: "2026-12-23"
  example: ran
---

scores takes labelled xarray objects and chooses what to average by dimension name, which suits gridded and station verification. The forecast comes first and the observation second, the reverse of scoringrules, and asymmetric metrics such as KGE change silently if you swap them.

Weights are normalised since 2.3.0 and may not contain NaN, so use zeros for excluded points. `include_components=True` in the threshold-weighted CRPS functions is deprecated since 2.5.0 because the components can mislead; ask for the total only.

```python
# pip install scores
import numpy as np, xarray as xr
from scores.probability import crps_for_ensemble, tail_tw_crps_for_ensemble

rng = np.random.default_rng(0)
obs = xr.DataArray(rng.normal(size=(50, 3)), dims=["time", "site"])
fcst = obs + xr.DataArray(rng.normal(size=(50, 3, 20)), dims=["time", "site", "member"])
crps = crps_for_ensemble(fcst, obs, "member", method="fair", preserve_dims="site")
tail = tail_tw_crps_for_ensemble(fcst, obs, "member", threshold=1.0, tail="upper")
```

Give either `reduce_dims` or `preserve_dims`; with neither, the result is one number. The default `method` is `"ecdf"`; use `"fair"` for a finite ensemble.

Docs: https://scores.readthedocs.io/en/stable/
