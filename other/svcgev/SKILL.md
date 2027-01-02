---
name: svcgev
description: svcGEV, an R package for spatial extremes that respond to climate indices. Use when mapping return levels or risk ratios of annual maxima by ENSO or IOD phase across many stations.
license: CC0-1.0
metadata:
  package: cran:svcGEV
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("svcGEV")`. `y` is a matrix of block maxima with sites in rows and blocks in columns. `climate` has one row per block.

```r
library(svcGEV)
sim <- sim_svcgev(n_sites = 30, n_years = 25, seed = 1)
fit <- svcgev(sim$y, sim$coords, climate = sim$climate, longlat = FALSE)
svc_effects(fit, n_draws = 300, seed = 1)
scen <- data.frame(x1 = c(-1.5, 1.5), x2 = c(-0.5, 0.5), row.names = c("negative", "positive"))
return_level(fit, period = 100, climate = scen, n_draws = 300, seed = 1)
risk_ratio(fit, climate = scen, n_draws = 300, seed = 1)
```

`longlat = TRUE` is the default and measures great-circle kilometres from longitude and latitude, so set it to `FALSE` for projected coordinates. Climate covariates shift the location through spatially varying coefficients and the log-scale through constant ones; the shape is one value for all sites.

Fit `type = "global"` and `type = "stationary"` as baselines, then compare them with `cv_svcgev()`. The model uses a Laplace approximation in TMB, and its intervals include the uncertainty of the hyperparameters.

Docs: https://cran.r-project.org/web/packages/svcGEV/vignettes/svcGEV.html
