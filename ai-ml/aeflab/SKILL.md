---
name: aeflab
description: aeflab, base R analysis of satellite embeddings. Use when decoding AlphaEarth values in R, finding similar places from a few examples, measuring change between years, or estimating class areas.
license: CC0-1.0
metadata:
  package: cran:aeflab
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("aeflab")`. It works on matrices with one row per pixel. It does not download data, so read the GeoTIFFs with `terra` first; the R package `alphaearth` can fetch them.

```r
library(aeflab)
s <- simulate_embeddings(n_per_class = 80, n_classes = 4, extent = 6000, patches = 3, seed = 2026)
X <- s$X                                   # real data: embedding_matrix(terra::rast(f), raw = TRUE)
score <- similarity_score(X, X[which(s$y == 1)[1:5], ], mode = "mean")
match <- score > otsu_threshold(score)
folds <- block_folds(s$xy, block_size = 1000, n_folds = 5, seed = 42)
cross_validate(X, s$y, folds, "knn", k = 5)$oa
aoa <- fit_aoa(X, folds)
inside <- aoa_inside(aoa, X)               # FALSE where the model has no similar training data
```

Set `raw = TRUE` for the stored 8-bit files and `raw = FALSE` for decoded values such as those from Earth Engine; the automatic guess can be wrong. Rows holding -128 become `NaN`, and the rest are scaled to unit length.

`change_trajectory(list(year1, year2, year3))` measures change per pixel. Each year-to-year step in `steps` is a cosine distance from 0 to 2, `total` adds the steps up, and `max_step` names the step of largest change. `area_estimate()` turns an accuracy matrix and mapped areas into areas with confidence intervals. `to_raster()` writes results back onto a template. Use block folds, as random ones overstate accuracy for neighbouring pixels.

Docs: https://geophilo1.gitlab.io/aeflab/
