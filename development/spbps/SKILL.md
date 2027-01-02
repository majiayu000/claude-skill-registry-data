---
name: spbps
description: spBPS, an R package for Bayesian spatial regression on large point data by predictive stacking. Use when MCMC kriging is too slow, or when older code calls BPS_weights() or BPS_combine().
license: CC0-1.0
metadata:
  package: cran:spBPS
  version: "2.0-1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spBPS")`. Call `spBPS()` for the whole job: it splits the data, fits each covariance setting in closed form, stacks them and samples predictions. Since 1.0-1 the building blocks such as `BPS_weights()`, `BPS_combine()` and `BPS_pred()` are no longer exported.

```r
library(spBPS)
set.seed(1); n <- 500; X <- cbind(1, rnorm(n)); crd <- matrix(runif(2 * n), n)
Y <- X %*% c(1, 2) + sin(4 * crd[, 1]) + rnorm(n, sd = 0.3)
fit <- spBPS(data = list(Y = Y, X = X), coords = crd,
  priors = list(mu_B = matrix(0, 2, 1), V_r = diag(10, 2), Psi = diag(1), nu = 3),
  hyperpar = list(alpha = c(0.5, 0.8), phi = c(3, 6)), subset_size = 250, draws = 100,
  newdata = list(X = cbind(1, rnorm(20)), coords = matrix(runif(40), 20)))
rowMeans(fit$predictive$Yu[, 1, ])
```

`Y` must be a matrix, with one column per outcome. No intercept is added, so put a column of ones in `X`. `draws` defaults to 0, which returns weights and no samples.

`hyperpar` is a grid of candidate values; keep it wide enough to cover plausible spatial decay `phi`. In 2.0-1 the parallel argument is `n_cores` (it was `cores` in 1.0-1), and `pred_batch_size` caps memory for many prediction sites. `predict()` also works on a saved fit.

Docs: https://lucapresicce.github.io/spBPS/
