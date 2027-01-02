---
name: xsdm
description: xsdm, an R package that fits a species niche from yearly climate series using stochastic demography. Use when year-to-year climate variability should shape the range model, or when simulating a virtual species.
license: CC0-1.0
metadata:
  package: cran:xsdm
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

Reach for xsdm when you hold a time series of climate rasters and presence/absence records, and averaging the years would hide the variability that limits the species. Input is a named list with one `SpatRaster` per variable and one layer per year. All variables need the same number of layers and the same grid.

`env_data_array()` turns that list into the locations x time x variables array the fitter expects. `optimize_likelihood()` returns parameters on an internal math scale, so pass `fit$best$par` through `math_to_bio()` before interpreting or mapping them. Rescale variables to similar magnitudes first (the bundled example divides by 100), and raise `num_starts` for real fits; the default is 100. The map holds probability of detection.

```r
install.packages("xsdm")
library(xsdm)
env <- list(bio1  = terra::unwrap(example_1$bio01) / 100,
            bio12 = terra::unwrap(example_1$bio12) / 100)
occ  <- example_1$occ_df                      # columns name, lon, lat, presence
arr  <- env_data_array(env, occ)
fit  <- optimize_likelihood(env_dat = arr, occ = occ$presence, num_starts = 4L)
suit <- habitat_suitability(param_list = math_to_bio(fit$best$par), env_list = env)
```

Docs: https://github.com/xsdm-project/xsdm-devel
