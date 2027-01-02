---
name: lama
description: LaMa 3, hidden Markov, semi-Markov and state-space models by maximum likelihood in R. Use when you fit HMMs to movement or ecological series with RTMB, or port code that calls make_matrices or forward_s.
license: CC0-1.0
metadata:
  package: cran:LaMa
  version: "3.1.0"
  checked: "2026-12-23"
  example: ran
---

You write the negative log likelihood in R, differentiate it with RTMB's `MakeADFun` (loaded with LaMa), and wrap the fitted object in `lama()`. That object gives `summary`, `plot`, `simulate`, `viterbi(mod)`, `stateprobs(mod)` and `pseudo_res(mod)`.

`statedens()` builds the density matrix for one data stream and handles missing values; multiply the matrices of several streams. Pass `"stationary"` as the first argument of `forward()` to start from the stationary distribution. Build design matrices with `modmat()`, semi-Markov likelihoods with `forward_hsmm()`, and covariate-dependent transitions with `tpm(beta, Z)`. The log likelihood is `mod$llk`, and penalty strengths are named `sp`.

```r
library(LaMa)
step <- trex$step[1:500]
par <- list(log_mu = log(c(0.3, 1)), log_sigma = log(c(0.2, 0.7)), eta = rep(-2, 2))
nll <- function(par) {
  getAll(par)
  Gamma <- tpm(eta)
  dens <- statedens(step, dgamma2, mean = exp(log_mu), sd = exp(log_sigma))
  -forward("stationary", Gamma, dens)
}
obj <- MakeADFun(nll, par, silent = TRUE)
opt <- nlminb(obj$par, obj$fn, obj$gr)
mod <- lama(obj)
summary(mod); states <- viterbi(mod)
```

Install with `install.packages("LaMa")`.

Docs: https://janolefi.github.io/LaMa/
