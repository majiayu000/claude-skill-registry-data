---
name: pytmd
description: pyTMD, ocean, load, solid Earth and pole tide prediction. Use when predicting tide height or currents at points or along a track, removing tides from altimetry, or porting pyTMD 2 code.
license: CC0-1.0
metadata:
  package: pypi:pyTMD
  version: "3.1.0"
  checked: "2026-12-23"
  example: ran
---

Solid Earth tides need no model files, so they make a quick test of an install:

```python
import numpy as np, pyTMD.compute

t = np.arange("2026-06-01", "2026-06-02", dtype="datetime64[h]")
tide = pyTMD.compute.SET_displacements(np.array([-4.1]), np.array([51.2]), t,
                                       crs=4326, standard="datetime", type="time series")
# xarray.DataArray in metres with dims (station, time)
```

For ocean tides call `pyTMD.compute.tide_elevations(x, y, t, directory=..., model="GOT5.5", ...)` with the same keywords, or `tide_currents`. Set `standard="datetime"` for datetime64 input; the default reads numbers as seconds since 2000-01-01. The default `type` is a trajectory, one time per point, so use `"time series"` for fixed stations.

Version 3 (December 2025) reads tide models as xarray datasets, and argument names are lower case. `pyTMD.io.load_database()` lists the model names. `pyTMD.datasets.fetch_gsfc_got` downloads GOT without an account. FES needs an AVISO registration and TPXO needs its own. Set `PYTMD_CACHE_DIR` to choose where models are kept.

Docs: https://pytmd.readthedocs.io/en/latest/
