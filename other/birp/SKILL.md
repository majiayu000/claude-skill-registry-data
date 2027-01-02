---
name: birp
description: birp, an R package for Bayesian trend tests on ecological counts. Use when testing whether a population is rising or falling, or whether an intervention changed its trend (BA, CI or BACI designs).
license: CC0-1.0
metadata:
  package: cran:birp
  version: "0.9.3"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("birp")`; building from source needs cmake. The data frame must have the columns `location`, `timepoint`, `counts` and `effort`, plus `CI_group` when you compare groups; without it all locations form one group. Pass a list of data frames, one per survey method, to estimate one trend from all of them.

```r
library(birp)
set.seed(1)
d <- data.frame(location = rep(c("a", "b", "c", "d"), each = 6), timepoint = rep(2018:2023, 4),
  counts = rpois(24, 30), effort = 5, CI_group = rep(c("control", "intervention"), each = 12))
dat <- birp_data_from_data_frame(d)
baci <- matrix(c("control", "intervention", 1, 1, 1, 2), nrow = 2)  # group, before, after
est <- birp(dat, timesOfChange = 2020, rate_design = baci, negativeBinomial = TRUE, verbose = FALSE)
prob_trend(est)       # P(gamma > 0) for each trend
prob_trend_diff(est)  # element [i, j] is P(gamma_i > gamma_j)
```

`gamma` is a log rate per time unit, so `exp(gamma) - 1` is the proportional change. Equal numbers in the design matrix share one trend.

The default likelihood is Poisson. For overdispersed counts fit `negativeBinomial = TRUE`, then `assess_NB(est)` says whether to keep it. Use `change = "step"` with `step_design` for a sudden jump, or `change = "both"`.

Docs: https://cran.r-project.org/package=birp
