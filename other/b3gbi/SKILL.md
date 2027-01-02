---
name: b3gbi
description: b3gbi, an R package that computes biodiversity indicators from GBIF occurrence cubes. Use when turning a GBIF species occurrence cube into richness, evenness or turnover maps and time series.
license: CC0-1.0
metadata:
  package: cran:b3gbi
  version: "1.1.3"
  checked: "2026-12-23"
  example: ran
---

Input is an occurrence cube, the aggregated CSV from GBIF's SQL downloads, with one row per species, grid cell and year. `process_cube()` detects EEA, MGRS, EQDGC and ISEA3H grids and common column names. Set the `cols_*` arguments when it misses one.

Indicators come in pairs ending `_map` and `_ts`. Add intervals to a time series with `add_ci()`; it resamples the cube if the optional package `dubicube` is installed and the yearly values otherwise, so check `ci_method` in the result.

Avoid these faults of the CRAN version, fixed on GitHub. Attach the package with `library(b3gbi)`, since bare `b3gbi::` indicator calls fail. `shapefile_path` does not restrict time series. `cum_richness_ts()` skips years without new species. ISEA3H maps can fail with PROJ 9.5 or later unless `dggridR` is installed.

```r
install.packages("b3gbi")
library(b3gbi)
cube <- process_cube(system.file("extdata", "denmark_mammals_cube_eqdgc.csv", package = "b3gbi"))
rich <- obs_richness_ts(cube, first_year = 1985)
occ  <- add_ci(total_occ_ts(cube, first_year = 1985), num_bootstrap = 100)
map  <- obs_richness_map(cube, level = "country", region = "Denmark")
plot(map)
```

Docs: https://b-cubed-eu.github.io/b3gbi/
