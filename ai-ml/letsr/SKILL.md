---
name: letsr
description: letsR, an R package for presence-absence matrices and macroecology maps. Use when mapping species richness in geographic, climate or trait space, or when drawing ranges from occurrence points.
license: CC0-1.0
metadata:
  package: cran:letsR
  version: "6.1"
  checked: "2026-12-23"
  example: ran
---

New since a model's training: 6.0 maps richness outside geography, with `lets.envpam()` for climate space and `lets.attrpam()` for trait space. Version 6.1 adds `lets.range()`, which draws ranges from points, and `lets.smooth()`, which fills gaps in environmental or trait space.

`lets.range()` clusters each species' points, wraps each cluster in a buffered concave hull and clips it by `crop_shp`. Keep `intersection = TRUE` for land species with a land polygon, and set it to `FALSE` for marine species to cut land away. `buf` and `eps_m` are in metres. It needs GEOS 3.11 or later. The result goes straight into `lets.presab()`.

Build the matrix with `remove.cells = FALSE` before `lets.envpam()`. Rasters are `terra` objects. The functions `lets.iucn()`, `lets.iucn.ha()` and `lets.iucn.his()` are gone.

```r
install.packages(c("letsR", "rnaturalearth", "rnaturalearthdata"))   # the last two for the land map
library(letsR)
occ <- data.frame(scientificName = "Example_brasiliensis",
                  decimalLongitude = c(-37.2, -36.8, -35.8, -34.5, -33.8),
                  decimalLatitude = c(-23, -22, -10.5, -8.5, -7))
land <- rnaturalearth::ne_countries(scale = 110, returnclass = "sf")
rng  <- lets.range(occ, crop_shp = land, intersection = FALSE, buf = 100000, plot_map = FALSE)
pam  <- lets.presab(rng, resol = 1)
```

Docs: https://brunovilela.github.io/letsR/
