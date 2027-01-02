---
name: ccva
description: ccva, an R package for climate change vulnerability assessment from species traits. Use when combining exposure, sensitivity and adaptive capacity into scores or classes, including species with missing data.
license: CC0-1.0
metadata:
  package: cran:ccva
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

ccva scores a table with one row per species or population. Tag the columns with `as_ccva()`, then pick a method in `ccva_combine()`: `"weighted"` (index), `"rule"` (Foden et al. 2013), `"latent"`, `"shape"` or `"penalised"`. The last three need outcomes such as Red List status or population trend.

Set `direction` with care. It defaults to +1, meaning a higher value is more exposure, more sensitivity, more adaptive capacity or, for an outcome, more vulnerable. Population trend and range change therefore take -1.

Rows with gaps are dropped unless `na_action = "keep"`, which the weighted, rule and latent methods can use. Judge a fitted model with `ccva_cv()`, since in-sample `ccva_validate()` is optimistic. `"shape"` needs the package scam and `"penalised"` needs glmnet.

```r
install.packages("ccva")
library(ccva)
x <- as_ccva(ccva_sim, id = "species", exposure = c("E1_risk", "E2_risk", "E3_risk"),
  sensitivity = grep("^s[0-9]+_", names(ccva_sim), value = TRUE),
  adaptive = grep("^a[0-9]+_", names(ccva_sim), value = TRUE),
  outcomes = c("iucn", "pop_trend", "range_change"),
  direction = c(pop_trend = -1, range_change = -1), na_action = "keep")
fit <- ccva_combine(x, "latent", shared_error = list(c("E1_risk", "E2_risk", "E3_risk")))
ccva_cv(fit, k = 5, seed = 1)$validation
```

Docs: https://github.com/DoostiH/ccva
