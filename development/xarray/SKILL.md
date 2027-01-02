---
name: xarray
description: xarray, labelled multi-dimensional arrays. Use when writing or updating code for NetCDF and Zarr data, especially code written for xarray before 2026.09.
license: CC0-1.0
metadata:
  package: pypi:xarray
  version: "2026.12.0"
  checked: "2026-12-23"
  example: ran
---

```python
import numpy as np, pandas as pd, xarray as xr

da = xr.DataArray(np.random.random(100), dims="time",
                  coords={"time": pd.date_range("2024-01-01", periods=100)})
monthly = da.resample(time="ME").mean()
q = da.quantile([0.1, 0.9], dim="time", method="linear")
week = da.time.dt.isocalendar().week
with xr.set_options(use_bottleneck=True):
    smooth = da.rolling(time=7, center=True).mean()
```

Version 2026.12.0 removed several old forms: use `method=` in `quantile` (was `interpolation=`), `dt.isocalendar().week` (was `dt.week`), `chunk({})` (was `chunk(None)`), and keywords for `groupby` and `resample`. It needs Python 3.12 and NumPy 2.2.

Since 2026.09.0 bottleneck is off by default, so rolling and NaN-skipping code may slow down; turn it on as above. `to_zarr` and `open_zarr` lost `zarr_version` (use `zarr_format`), `synchronizer` and `chunk_store`. Zarr arrays with variable chunk sizes open after `zarr.config.set({"array.rectilinear_chunks": True})`; writing them is unsupported.

Docs: https://docs.xarray.dev/en/stable/
