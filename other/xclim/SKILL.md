---
name: xclim
description: xclim, a Python library of climate indicators on xarray with unit checks and CF metadata. Use when computing heat, cold, rain, snow or drought indicators from daily data, or porting xclim 0.x code to 1.0.
license: CC0-1.0
metadata:
  package: pypi:xclim
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

Version 1.0 changes three things that break older code. Indicators such as `xclim.atmos.tx_days_above` return a `Dataset`, so select the variable from it, or restore the old return type with `xclim.set_options(as_dataset=False)`. The plain functions moved from `xclim.indices` to `xclim.compute` and still return a `DataArray`. Bias adjustment is the separate `xsdba` package.

Hydrological indicators take streamflow as `rivo` (was `q`). `mask_between_doys` became `select_between_doys` and returns values. From 1.0.1, `standardized_precipitation_index` defaults to a two-parameter gamma, and Thornthwaite and FAO-56 evapotranspiration results changed after fixes, so recompute stored baselines. Inputs need a `units` attribute, and `standard_name` and `cell_methods` avoid warnings.

```python
# pip install xclim
import numpy as np, pandas as pd, xarray as xr
import xclim

time = pd.date_range("2000-01-01", "2009-12-31", freq="D")
season = 15 + 12 * np.sin(2 * np.pi * (time.day_of_year.values - 110) / 365.25)
tx = xr.DataArray(season, coords={"time": time}, dims="time", attrs={
    "units": "degC", "standard_name": "air_temperature", "cell_methods": "time: maximum"})
hot = xclim.atmos.tx_days_above(tasmax=tx, thresh="25 degC", freq="YS")["tx_days_above"]
raw = xclim.compute.tx_days_above(tx, thresh="25 degC", freq="YS")
```

Docs: https://xclim.readthedocs.io/en/stable/transition_v1.html
