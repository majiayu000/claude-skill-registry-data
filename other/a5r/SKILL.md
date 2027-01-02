---
name: a5r
description: a5R, the A5 equal-area pentagonal grid in R. Use when binning points or polygons into equal-area global cells, or migrating A5 cell ids stored before version 1.0.
license: CC0-1.0
metadata:
  package: cran:a5R
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

A5 cells at one resolution all have the same area, so counts per cell compare directly between latitudes.

```r
library(a5R)
library(sf)
nc <- st_read(system.file("shape/nc.shp", package = "sf"), quiet = TRUE) |>
  st_transform(4326)

cell  <- a5_lonlat_to_cell(-3.19, 55.95, resolution = 10)
a5_cell_area(10)
cover <- a5_polygon_to_cells(nc, resolution = 7, containment = "overlapping")
a5_cell_to_parent(cell, parent_resolution = 5)
```

Arguments go longitude first, in degrees. `a5_polygon_to_cells()` returns one compacted covering per feature. Call `a5_uncompact(cover, simplify = FALSE)` to get a list with each feature's cells at one resolution. The default joins them into one vector, which loses the feature and repeats cells that features share.

Version 1.0.0 changed every cell id. Run `a5_migrate()` once on ids saved by 0.x, or index the data again, and never join old ids to new ones. The same release renamed functions and arguments, among them `a5_line_string_to_cells()`, `a5_threads()` and `parent_resolution`. Building from source needs a Rust toolchain.

Docs: https://belian-earth.github.io/a5R/
