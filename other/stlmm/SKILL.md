---
name: stlmm
description: stLMM, an R package for Bayesian spatial and space-time mixed models. Use when fitting NNGP, CAR, DAGAR or AR(1) effects by MCMC, or doing small-area estimation from plots or areal direct estimates.
license: CC0-1.0
metadata:
  package: cran:stLMM
  version: "0.0.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("stLMM")`. One formula holds every term: `iid()`, `ar1()`, `gp()`, `nngp()`, `car()`, `dagar()`, `car_time()`, `dagar_time()` and `resid()`. Each process term needs its own priors, in a block named by term and position such as `nngp_1`.

```r
library(stLMM)
set.seed(1); n <- 100
d <- data.frame(lon = runif(n), lat = runif(n), x = rnorm(n))
d$y <- 1 + d$x + sin(4 * d$lon) + rnorm(n, sd = 0.3)
fit <- stLMM(y ~ x + nngp(lon, lat, m = 15, cov_model = "exp"), data = d[1:90, ],
  priors = list(resid = list(tau_sq = half_t(df = 3, scale = 0.5)),
                nngp_1 = list(sigma_sq = half_t(df = 3, scale = 1), phi = uniform(2, 30))),
  n_samples = 500, verbose = FALSE)
rec <- stLMM::recover(fit, sub_sample = list(start = 201, thin = 2))
summary(predict(rec, newdata = d[91:100, ], y_samples = TRUE))
```

For a Gaussian model with a process term, call `recover()` before `predict()`; predicting from the fit itself stops with an error. `half_t()` sets the prior on the standard deviation, while `ig()` acts on the variance. For areal direct estimates with known sampling variance, add `resid(model = "fixed", variance = vhat)`.

The GitHub README describes a later development version. In CRAN 0.0.5, `ar1(time)` treats sorted unique times as adjacent steps, so gaps in the years are ignored.

Docs: https://finleya.github.io/stLMM/
