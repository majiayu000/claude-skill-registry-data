---
name: h3sdm
description: h3sdm, an R package for species distribution models on H3 hexagons with tidymodels. Use when occurrences and predictors should be summarised per hexagon, or when refitting h3sdm models made before 0.1.9.
license: CC0-1.0
metadata:
  package: cran:h3sdm
  version: "0.1.9"
  checked: "2026-12-23"
  example: ran
---

Every step works on an `sf` grid keyed by `h3_address`. `h3sdm_extract_num()` takes area-weighted means of raster layers, and models are ordinary parsnip specifications.

Refit anything made with earlier versions. Before 0.1.8 `final_model` was fitted to the first fold's training set only (four fifths of the data with `v = 5`), and 0.1.8 mixed projected and degree coordinates when the input was projected. Area-of-applicability results for GAMs also changed in 0.1.9.

Use `h3sdm_pa_from_records()` for your own points. `h3sdm_pres()` downloads records for a species name instead, and `h3sdm_pa()` then adds pseudo-absences from its result plus the predictors.

```r
install.packages("h3sdm")
library(h3sdm); library(tidymodels)
bio <- terra::rast(system.file("extdata", "bioclim_current.tif", package = "h3sdm"))
names(bio) <- gsub(".*bio_", "bio", names(bio))
preds <- h3sdm_predictors(h3sdm_extract_num(bio[[c("bio1", "bio12")]],
                                            h3sdm_get_grid(cr_outline_c, res = 7)))
occ <- terra::spatSample(bio[[1]], 80, na.rm = TRUE, xy = TRUE)   # stand-in for real records
pa  <- h3sdm_pa_from_records(occ, cr_outline_c, res = 7, n_pseudoabs = 200, lon_col = "x", lat_col = "y")
dat <- h3sdm_data(pa, preds)
wf  <- h3sdm_workflow(logistic_reg(), h3sdm_recipe(dat))
fit <- h3sdm_fit_model(wf, h3sdm_spatial_cv(dat, v = 5))
map <- h3sdm_predict(fit, preds)
```

Docs: https://manuelspinola.github.io/h3sdm/
