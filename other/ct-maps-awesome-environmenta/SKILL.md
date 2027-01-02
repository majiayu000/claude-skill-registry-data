---
name: ct
description: ct, R package for camera-trap data from metadata to activity and density. Use when estimating density of unmarked animals (REM, distance sampling, REST, TTE, STE) or activity patterns in R.
license: CC0-1.0
metadata:
  package: cran:ct
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("ct")`. It covers cleaning, activity and several density methods for unmarked animals: `ct_fit_rem()`, `ct_fit_ds()`, `ct_fit_rest()`, `ct_fit_tte()`, `ct_fit_ste()` and `ct_fit_ise()`.

```r
library(ct); library(dplyr)
data(penessoulou)
indep <- penessoulou |>
  filter(project == "Last") |>
  group_by(species, camera) |>
  group_modify(~ ct_independence(.x, datetime = datetimes,
                                 format = "%Y-%m-%d %H:%M:%S", threshold = 1800)) |>
  ungroup()
buffalo <- filter(indep, species == "Syncerus caffer")
rad <- ct_to_radian(times = format(buffalo$datetime, "%H:%M:%S"))
ct_fit_activity(rad, sample = "data", n_bootstrap = 100)$activity
```

Group the data yourself before `ct_independence()`, as above. In 0.5.0 its `species_column` and `site_column` arguments carry the last kept time from one group into the next and can drop a group's first record. The development version fixes this. `threshold` is in seconds, and the time column comes back named `datetime`.

Version 0.5.0 also ignores `kmax` and `adjust` in `ct_overlap_estimates()`. `ct_fit_activity()` takes times in radians. Spatial functions such as `ct_spatial_coverage()` need `sf` and `terra`, which you install yourself.

Docs: https://stangandaho.github.io/ct/
