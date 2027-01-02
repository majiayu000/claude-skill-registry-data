---
name: sf
description: sf, vector geometry in R. Use when comparing two layers row by row, moving counts or densities between polygons and grids, or fixing sf code that broke after an update.
license: CC0-1.0
metadata:
  package: cran:sf
  version: "1.1-4"
  checked: "2026-12-23"
  example: ran
---

Since 1.1-1 most two-layer functions, such as `st_intersects()`, `st_distance()` and `st_intersection()`, take `by_element = TRUE`, which compares row 1 with row 1, row 2 with row 2 and so on. `st_intersects(a, b, by_element = TRUE)` returns a plain logical vector, so a loop or `mapply()` is no longer needed. In 1.1-4 `st_union()` rejects the argument and `st_disjoint()` still returns a list, so use `!st_intersects(a, b, by_element = TRUE)` for that one.

`st_interpolate_aw()` does more. `weights` names a column in the target layer, such as addresses per cell, and shares counts by it instead of by area (experimental, `extensive = TRUE` only). With `extensive = FALSE`, `include_non_intersected = TRUE` divides by the whole target area. The method for stars rasters moved here from the stars package in 1.1-3, so update both together.

In 1.1-4 `st_intersection(dimensions = "polygon")` keeps only polygon results, dropping the stray points and lines that break later steps. sf now needs R 4.1 or newer.

```r
# install.packages("sf")
library(sf)
pts <- function(x) st_sfc(lapply(x, function(i) st_point(c(i, 0))))
a <- st_sf(id = 1:3, geometry = st_buffer(pts(1:3), 0.6))
b <- st_sf(id = 1:3, geometry = pts(c(1.2, 5, 3)))
st_intersects(a, b, by_element = TRUE)   # TRUE FALSE TRUE
```

Docs: https://r-spatial.github.io/sf/news/index.html
