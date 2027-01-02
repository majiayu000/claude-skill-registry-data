---
name: nicher
description: nicheR, an R package that builds virtual species from ellipsoid niches. Use when simulating occurrences with a known niche or sampling bias to test an SDM, or when code from the nicheR website fails on the CRAN version.
license: CC0-1.0
metadata:
  package: cran:nicheR
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

The website and GitHub document 0.2.0, which renames arguments that CRAN 0.1.0 still uses. Check `packageVersion("nicheR")` first.

On 0.1.0 (CRAN): `build_ellipsoid(range = )` with default `cl = 0.99`; `sample_data(n_occ = )` with `sampling` of `"centroid"`, `"edge"` or `"random"`; `virtual_data(effect = "direct" or "inverse")`.

On 0.2.0 (GitHub): `build_ellipsoid(ranges = )` with default `cl = 0.95`; `sample_data(n = )` with `"uniform"` in place of `"random"`; `virtual_data(sampling = "centroid" or "edge")`. Set `cl` yourself so results match across versions.

`predict()` returns `suitability` without a cut-off. Ask for `suitability_truncated = TRUE` and sample from the `suitability_trunc` layer to keep points inside the ellipsoid. On 0.1.0 sampling uses `seed = 1` by default, so change it for each replicate; on 0.2.0 the default is `NULL`, so set one to repeat a result.

```r
install.packages("nicheR")
library(nicheR)
bios <- terra::rast(system.file("extdata/ma_bios.tif", package = "nicheR"))
ell  <- build_ellipsoid(range = data.frame(bio_1 = c(22, 28), bio_12 = c(1000, 3500)), cl = 0.95)
pred <- predict(ell, newdata = bios[[ell$var_names]], suitability_truncated = TRUE)
occ  <- sample_data(n_occ = 100, prediction = pred, prediction_layer = "suitability_trunc",
                    sampling = "centroid", strict = TRUE)
```

Docs: https://castanedam.github.io/nicheR/
