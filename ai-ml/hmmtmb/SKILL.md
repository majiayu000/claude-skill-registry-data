---
name: hmmtmb
description: hmmTMB, hidden Markov models in R with mgcv-style smooths and random effects. Use when finding behavioural states in tracks or sensor series, or forecasting a series that switches between states.
license: CC0-1.0
metadata:
  package: cran:hmmTMB
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 2.0.0 adds forecasting and spatial fields. `Forecast$new()` takes a fitted model and gives the predictive density for each step ahead at the fitted parameter values, so its intervals leave out parameter uncertainty. `quantile()` and `mean()` need the variable name first. Set `preset_eval_range` yourself: the default is 100 points over the training range, with each end moved out by 10 percent of its own value, which adds almost nothing at an end near zero. If the model has covariates, give their future values in `forecast_data`.

For space, use `s(x, y, bs = "spde", xt = list(mesh = mesh))` with a `fmesher` mesh. INLA is not needed. Refit models that had several smooth terms in one formula: earlier versions biased their smoothing.

The classes are R6: build `MarkovChain`, then `Observation`, then `HMM`, and call `fit()`, which changes the object in place.

```r
# install.packages("hmmTMB")
library(hmmTMB)
state <- rep(rep(1:2, each = 20), 10)
d <- data.frame(ID = 1, step = rgamma(400, c(1, 9)[state], c(1, 3)[state]))
hid <- MarkovChain$new(data = d, n_states = 2)
obs <- Observation$new(data = d, dists = list(step = "gamma2"),
                       par = list(step = list(mean = c(1, 3), sd = c(1, 1))))
m <- HMM$new(obs = obs, hid = hid); m$fit(silent = TRUE)
f <- Forecast$new(hmm = m, n = 14)
f$quantile("step", probs = c(0.1, 0.5, 0.9))
```

Docs: https://github.com/TheoMichelot/hmmTMB
