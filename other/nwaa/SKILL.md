---
name: nwaa
description: nwaa, an R client for the USGS National Water Availability Assessment. Use when pulling modelled water use, streamflow components, soil moisture or water availability for US HUC12 watersheds.
license: CC0-1.0
metadata:
  package: cran:nwaa
  version: "0.1.4"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("nwaa")`. The service returns model output for the conterminous United States by HUC12 watershed, ending in 2020 or 2021. It has no gauge records.

```r
library(nwaa)
nwaa_catalog()                 # 10 models with variables, units and periods
p <- nwaa_atmos(variable_ids = "precip", location_type = "huc12",
                location_id = "180300010602", time_res = "monthly",
                range = "custom", start = "2020-01", end = "2020-03")
h <- nwaa_hydro(variable_ids = c("incbsflow", "actet"), location_type = "huc8",
                location_id = "18030012", range = "custom", start = "2020-01", end = "2020-12")
```

`nwaa_water_use()` covers irrigation, public supply and thermoelectric use and needs a `model_id`; `nwaa_iwa()` gives water availability and the supply and use index (`sui`). Set `range = "custom"`, or `start` and `end` are not used: the default returns only the latest time step.

States are lower-case postal codes (`statecd`, `"ca"`) and counties are 5-digit FIPS codes. Value columns carry the unit in their name, as in `precip_mm/mo`, so quote them with backticks. Soil moisture in mm (`soilmst`) and recharge come only from the component models, for example `model_id = "wqn-nhmprms-conus-nwaa-v1"`; the default ensemble gives soil moisture as a fraction (`soilmstfr`).

Docs: https://laljeet.github.io/nwaa/
