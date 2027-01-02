---
name: mrangr
description: mrangr, an R package that simulates communities of interacting species on real maps. Use when generating virtual metacommunities, invasions or changing habitat, or survey data with known detection error.
license: CC0-1.0
metadata:
  package: cran:mrangr
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

mrangr extends the single-species rangr simulator to several species. Give it one carrying-capacity layer per species, on a projected grid, and an interaction matrix `a`. `a[i, j]` is the effect of one individual of species j on species i, negative for competition, and the diagonal must be `NA`.

Dispersal settings such as `rate` pass through `...` to `rangr::initialise()` and are in map units: `rate = 1 / 500` means a mean distance of 500 m on a metre grid. For habitat that changes over time, pass `K_map` as a list with one multi-layer raster per species.

`sim_com()` returns abundances in `N_map` as rows x columns x time x species. `virtual_ecologist()` samples them, with observation error of type `"rlnorm"` or `"rbinom"`.

```r
install.packages("mrangr")
library(mrangr)
K   <- terra::rast(system.file("input_maps/K_map_eg.tif", package = "mrangr"))[[1:2]]
a   <- matrix(c(NA, -0.8, -0.8, NA), nrow = 2)
com <- initialise_com(K_map = K, n1_map = round(K / 2), r = 1.1, a = a, rate = 1 / 500)
sim <- sim_com(com, time = 20, burn = 5)
obs <- virtual_ecologist(sim, prop = 0.01, obs_error = "rbinom", obs_error_param = 0.8)
```

Docs: https://popecol.github.io/mrangr/
