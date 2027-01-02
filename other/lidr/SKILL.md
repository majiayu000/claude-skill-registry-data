---
name: lidr
description: lidR, airborne and terrestrial lidar processing for forestry in R. Use when turning point clouds into ground models, canopy height, tree crowns or structure metrics.
license: CC0-1.0
metadata:
  package: cran:lidR
  version: "4.3.4"
  checked: "2026-12-23"
  example: ran
---

Version 4.3.0 adds algorithms for ground and canopy. `ptd()` classifies ground by densifying a triangulated surface, and works inside `classify_ground()`; the manual strongly recommends it over the older ones. `spikefree()` builds a canopy height model without the pits that first returns leave, and works inside `rasterize_canopy()`. Set its `freeze_distance` to about three times the average pulse spacing, or use `lspikefree()`, which adapts to local density and is meant for first returns spaced under 0.7 m. `point_metrics()` is back after its removal in 4.1.2.

Read files with `readALS()` or `readTLS()`, since `readLAS()` has to guess the lidar type. `classify_ground()` overwrites ground classes already in the file. Rasters come back as terra objects.

```r
# install.packages("lidR")
library(lidR)
las <- readALS(system.file("extdata", "Topography.laz", package = "lidR"))
las <- classify_ground(las, ptd())
las <- normalize_height(las, tin())
chm <- rasterize_canopy(las, res = 0.5, spikefree(freeze_distance = 1.5, height_buffer = 0.5))
```

Docs: https://github.com/r-lidar/lidR/blob/master/NEWS.md
