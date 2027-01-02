---
name: ngme2
description: ngme2, an R package for latent models driven by non-Gaussian noise. Use when a spatial field or time series has jumps, skew or heavy tails that a Gaussian SPDE or AR(1) model smooths away.
license: CC0-1.0
metadata:
  package: cran:ngme2
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("ngme2")`. Models are built by function calls inside `f()`, such as `ar1()` or `matern()`; string names like `model = "ar1"` are rejected. Noise types include `noise_nig()`, `noise_gal()`, `noise_t()`, `noise_skew_t()` and `noise_normal()`.

```r
library(ngme2)
set.seed(1); d <- data.frame(t = 1:300)
d$y <- as.numeric(arima.sim(list(ar = 0.7), 300)) + rnorm(300, sd = 0.3)
fit <- ngme(y ~ 0 + f(t, name = "ar", model = ar1(), noise = noise_nig()), data = d,
            family = "normal", control_opt = control_opt(iterations = 200, n_parallel_chain = 2, seed = 1))
ngme_result(fit, "ar")
predict(fit, map = list(ar = 301:305))[c("mean", "sd")]
```

Give each `f()` term a `name`. `predict()` takes `map`, a list keyed by those names, plus `data` for fixed effects. Estimation is stochastic gradient descent over several chains, so heed the convergence warning and raise `iterations` or look at `traceplot()`. The short run above does warn.

Version 1.0.0 fixed biased fixed-effect estimates under non-Gaussian measurement noise, and a wrong advection term in non-separable `spacetime()` models. Refit older models that used either.

Docs: https://davidbolin.github.io/ngme2/
