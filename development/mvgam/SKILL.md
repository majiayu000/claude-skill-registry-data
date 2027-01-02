---
name: mvgam
description: mvgam 2, Bayesian dynamic GAMs for ecological time series in R. Use when you model counts or other series with smooths plus a latent trend, or port mvgam 1.x code with trend_model, use_lv or nb().
license: CC0-1.0
metadata:
  package: cran:mvgam
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 2 builds on brms and most 1.x code needs rewriting. The first formula is a brms observation model. The latent process goes in `trend_formula` as a constructor: `~ AR(p = 1)`, `RW()`, `VAR()`, `CAR()`, `ZMVN()`, `PW()` or `LLT()`, with `n_lv` and `trend_map` as its arguments.

Data are in long format with `time` and a factor `series` column, needed even for one series. The default family is `gaussian()`; write `negbinomial()`, `student()` and `Beta()`. Get priors with `get_prior()`, plots with `plot()`, and cross-validation with `lfo_cv()`. `forecast()` carries the trend forward, while `predict()` leaves the fitted trend out and `process_error` is FALSE by default. Iterations are `iter` and `warmup`. A fit needs rstan or cmdstanr and a C++ toolchain.

```r
library(mvgam)
set.seed(1)
dat <- data.frame(time = 1:60, series = factor("a"), x = rnorm(60))
dat$y <- rpois(60, exp(1 + 0.3 * dat$x + arima.sim(list(ar = 0.7), 60, sd = 0.3)))
fit <- mvgam(y ~ x, trend_formula = ~ AR(p = 1),
             data = dat[1:50, ], family = poisson())
summary(fit)
fc <- forecast(fit, newdata = dat[51:60, ])
score(fc, score = "crps")
```

Install with `install.packages("mvgam")`.

Docs: https://nicholasjclark.github.io/mvgam/
