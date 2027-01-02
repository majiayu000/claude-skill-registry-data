---
name: spffbs
description: spFFBS, an R package for Bayesian dynamic models of several outcomes at fixed sites over time. Use when forecasting multivariate space-time data and averaging over covariance settings instead of running MCMC.
license: CC0-1.0
metadata:
  package: cran:spFFBS
  version: "1.0-1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spFFBS")`. It filters forward for each pair of `tau` and `phi` in the grid, weights them by predictive stacking, then optionally samples backward, forecasts and interpolates.

```r
library(spFFBS)
set.seed(42); n <- 50; nt <- 10; p <- 2; q <- 2
D <- as.matrix(dist(matrix(runif(n * 2), ncol = 2)))
Y <- array(rnorm(n * q * nt), c(n, q, nt)); X <- array(rnorm(n * p * (nt + 2)), c(n, p, nt + 2))
prior <- make_prior(m0 = matrix(0, n + p, q), C0 = diag(n + p), nu0 = 3, Psi0 = diag(q), p = p)
fit <- spFFBS(Y, X[, , 1:nt], D, grid = list(tau = c(0.5, 0.9), phi = c(2, 6)), prior = prior,
              do_BS = TRUE, do_forecast = TRUE, tnew = 2, X_all = X, L = 100, verbose = FALSE)
data.frame(model = attr(fit$Wi, "model_labels"), weight = fit$Wglobal)
dim(fit$forecast$Y_pred)
```

`Wglobal` has no names and runs through the grid backwards, with the last `tau` and `phi` first, so read it beside the labels as above.

Arrays are sites by variables by time. Version 1.0-1 takes covariates as the array `X`, where 0.0-2 took the observation matrix `P`. The system matrix is now `G_beta` (p by p) plus the scalar `rho`, both identity by default. Build the prior with `make_prior()`.

Forecasting needs `X_all`, the covariates for observed and future times together. `Y_pred` is sites by outcomes by draws by time, and its time axis covers the observed steps as well as the new ones.

Docs: https://lucapresicce.github.io/spFFBS/
