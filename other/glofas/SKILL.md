---
name: glofas
description: GloFAS, global daily river discharge reanalysis and forecasts at 0.05 degrees from the CEMS Early Warning Data Store. Use when you need river flow or runoff where gauges are missing, or must repair an old GloFAS request.
license: CC0-1.0
metadata:
  package: url:https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
  version: "5.0"
  checked: "2026-12-23"
  example: read
---

GloFAS v5.0 became the operational forecast on 9 December 2026. Its reanalysis runs from 1980. Requests written for v4 fail, because the keywords changed:

- `system_version`: `operational` is gone. Use `version_5_0`, one version per forecast request. For v4 forecasts use `version_4_0` up to 8 December 2026 and `version_4_0_legacy` after it, for ten months.
- The historical set takes `year`, `month`, `day` and a new `timespan`: `time_mean` for discharge and runoff, `instantaneous` for snow and soil wetness.
- Forecasts take the same `timespan`, plus `leadtime_hour`, `forcing` (`ecmwf_ifs` or `ecmwf_aifs`) and `product_type` `control_forecast`, `ensemble_perturbed_forecasts` or `aifs_single_forecast`.

Forecasts to 46 days are in the new `cems-glofas-subseasonal`. Discharge is in m3/s. Version 5 was recalibrated, so keep thresholds, bias corrections and forecasts on one version. Use the data store's own address and a free token, and accept the licence on the dataset page once.

```python
# pip install "cdsapi>=0.7.7"
import cdsapi

client = cdsapi.Client(url="https://ewds.climate.copernicus.eu/api", key="YOUR-TOKEN")
client.retrieve("cems-glofas-historical", {
    "system_version": ["version_5_0"], "hydrological_model": ["lisflood"],
    "product_type": ["consolidated"], "timespan": ["time_mean"],
    "variable": "average_river_discharge_in_the_last_24_hours",
    "year": ["2024"], "month": ["01"], "day": ["01", "02"],
    "data_format": "netcdf", "download_format": "unarchived",
    "area": [51.5, -4.5, 50.5, -3.5]}, "glofas.nc")   # north, west, south, east
```

Docs: https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
