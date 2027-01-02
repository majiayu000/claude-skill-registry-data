---
name: xrmhw
description: xrMHW, marine heatwave and cold-spell detection on xarray grids, at the surface and at depth. Use when detecting events in satellite or model temperature, or applying a fixed climatology to new data.
license: CC0-1.0
metadata:
  package: github:Gabo2000s/xarray_MHW-xrMHW-
  version: "3.1.0"
  checked: "2026-12-23"
  example: ran
---

Install from GitHub and import it as `xrMHW`. Chunk the grid in space and keep each time series whole.

```python
import xrMHW     # pip install git+https://github.com/Gabo2000s/xarray_MHW-xrMHW-.git

ds = ds.chunk({"time": -1, "latitude": 50, "longitude": 50})     # daily, variable thetao
mhw = xrMHW.xrMHW_func(ds, temp_var_name="thetao", clim_period=(1991, 2020))
annual = xrMHW.xrMHW_annual(mhw)          # includes mhw_days

clim = xrMHW.xrMHW_clim(ds, "thetao", (1991, 2020))
new = xrMHW.xrMHW_events(ds.sel(time="2022"), "thetao", clim)
```

`clim_period` is required. Use the last two calls to score new days against a saved climatology. Set `cold_spells=True` for cold spells, whose variables start with `mcs_`. Durations are per grid cell.

Version 3.0 (November 2026) changed the climatology and renamed `threshold` to `mhw_threshold` and `mcs_threshold`, so rebuild catalogues made with version 2. Convert model calendars such as `noleap` with `ds.convert_calendar("standard")` first, or it raises `ValueError`. The `baseline` argument also offers detrended and shifting baselines; state which one you used.

Docs: https://github.com/Gabo2000s/xarray_MHW-xrMHW-
