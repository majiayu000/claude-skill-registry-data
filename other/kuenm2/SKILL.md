---
name: kuenm2
description: kuenm2, an R package that calibrates, selects and projects Maxent-style and GLM niche models. Use when tuning features and regularisation, projecting to climate scenarios, or replacing kuenm and its Java Maxent.
license: CC0-1.0
metadata:
  package: cran:kuenm2
  version: "0.1.5"
  checked: "2026-12-23"
  example: ran
---

kuenm2 is the authors' new version of kuenm. It fits `maxnet` models or GLMs inside R, so no maxent.jar is needed, and it passes R objects between steps; a fixed folder layout is needed only for projections to many scenarios.

The chain is `prepare_data()`, `calibration()`, `fit_selected()`, `predict_selected()`. `calibration()` already selects models: `error_considered` is the allowed omission error in percent, and `delta_aic` defaults to 2. Use `project_selected()` for many scenarios. Predictions come back as a list; `General_consensus` holds the median, mean, standard deviation and range when there are several replicates or models.

In 0.1.5 GLM predictions default to a Maxent-style cloglog scale that removes the effect of background weights, so GLM values and thresholds from earlier versions are not comparable, and GLMs saved by them must be refitted. 0.1.4 added `replace_partition()` for spatial blocks made with ENMeval or flexsdm.

```r
install.packages("kuenm2")
library(kuenm2)
data(occ_data)
vars <- terra::rast(system.file("extdata", "Current_variables.tif", package = "kuenm2"))
vars <- vars[[c("bio_1", "bio_7", "bio_12", "bio_15")]]
d  <- prepare_data(algorithm = "maxnet", occ = occ_data, x = "x", y = "y",
                   raster_variables = vars, features = c("l", "lq"), r_multiplier = c(1, 3))
m  <- calibration(d, error_considered = 10)
fm <- fit_selected(m, n_replicates = 4)
p  <- predict_selected(fm, new_variables = vars)$General_consensus
```

Docs: https://marlonecobos.github.io/kuenm2/
