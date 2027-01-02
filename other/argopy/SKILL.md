---
name: argopy
description: argopy, Argo float data as xarray. Use when fetching ocean temperature, salinity or BGC profiles by region, float or profile, or estimating nutrients and carbonate chemistry from float oxygen.
license: CC0-1.0
metadata:
  package: pypi:argopy
  version: "1.5.0"
  checked: "2026-12-23"
  example: ran
---

A region is longitude, latitude, pressure in decibars, then dates. The result is a flat list of points, so convert it to profiles before you interpolate.

```python
from argopy import DataFetcher

box = [-20, -15, 45, 50, 0, 100, "2024-06-01", "2024-06-15"]
points = DataFetcher(src="erddap", ds="phy", mode="standard").region(box).to_xarray()
profiles = points.argo.point2profile()
levels = profiles.argo.interp_std_levels([10, 50, 90])
```

For climate work use `mode="research"`, which keeps delayed-mode data flagged good; `"expert"` returns everything with its flags. Use `.float(wmo)` or `.profile(wmo, cycle)` in place of `.region(box)`.

For biogeochemical floats use `DataFetcher(ds="bgc", params="DOXY", measured="DOXY")`. Since 1.4.0 the dataset has `ds.argo.canyon_b.predict()` for nutrients and carbonate variables and `ds.argo.content.predict()` for a consistent carbonate set. Install PyCO2SYS, numba and joblib for these.

Version 1.5.0 deprecates `src="argovis"` and `ArgoNVSReferenceTables`; use `ArgoReferenceTable` for the latter. It also adds `ArgoFloat.open_profile()`. A "No module named pip" message during import is harmless.

Docs: https://argopy.readthedocs.io/en/latest/
