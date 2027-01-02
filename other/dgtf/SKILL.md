---
name: dgtf
description: dgtf, Bayesian state-space models for count series in R. Use when you model case or event counts with lagged self-excitation, estimate a reproduction number, or want variational and MCMC fits from one call.
license: CC0-1.0
metadata:
  package: cran:dgtf
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Fits Hawkes, distributed-lag, Koyck and autoregressive count models with Poisson or negative binomial observations. `dgtf()` takes `method = "hva"` (hybrid variational, the default; `"vb"` means the same) or `"mcmc"`.

A parameter is estimated only if it appears in `dgtf_prior()`. Everything left out stays fixed at the value in the model object, without a message. Match `control` to the method: `vb_control()` for the variational fits, `mcmc_control()` for MCMC. `summary(fit)` prints a convergence check for the variational run; raise `iter` when it reports no clear stabilization. Forecast a fit with `dgtf_forecast_fit()`, whose interval is fixed at 95%; ask for `return_samples = TRUE` to compute others.

```r
library(dgtf)
y <- covid_scz_2020[1:150]
mod <- dgtf_hawkes(obs = "nbinom", W = 0.01, seasonality = seas_period(1, init = 2))
prior <- dgtf_prior(W = inv_gamma(1, 1), rho = inv_gamma(1, 1),
                    seasonality = normal(0, 10))
fit <- dgtf(y, mod, prior, method = "hva", control = vb_control(iter = 300), seed = 1)
summary(fit)
fc <- dgtf_forecast_fit(fit, h = 7, return_samples = TRUE)
fc$quantiles
```

Install with `install.packages("dgtf")`.

Docs: https://cran.r-project.org/web/packages/dgtf/vignettes/getting-started.html
