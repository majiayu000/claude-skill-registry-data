---
name: rtmb
description: RTMB, automatic differentiation and the Laplace approximation for models in plain R. Use when you fit state-space or random-effects models by maximum likelihood without writing TMB C++, or port code that calls dsn.
license: CC0-1.0
metadata:
  package: cran:RTMB
  version: "3.0"
  checked: "2026-12-23"
  example: ran
---

Write the negative log likelihood as an R function of a parameter list and pass it to `MakeADFun`; list latent states in `random`. `%~%` adds log densities, so the function needs no explicit sum. Wrap the response in `OBS()` to get one-step residuals from `oneStepPredict` and to simulate.

Version 3.0 removed `dsn` and `dSHASHo`. The RTMBdist package has the skew normal as `dskewnorm(x, xi, omega, alpha)`, along with many other densities. Since 1.9 matrix products are taped element by element by default; `TapeConfig(matmul = "atomic")` can be faster and lighter for large dense products. Inside your own R package, add `"[<-" <- ADoverload("[<-")` to a function that assigns AD values into a numeric vector; scripts do not need it.

```r
library(RTMB)
set.seed(1)
y <- cumsum(rnorm(80, 0, 0.3)) + rnorm(80, 0, 0.5)
nll <- function(par) {
  getAll(par)
  y <- OBS(y)
  u[1] %~% dnorm(0, 10)
  u[-1] %~% dnorm(u[-80], exp(log_proc))
  y %~% dnorm(u, exp(log_obs))
}
par <- list(log_proc = 0, log_obs = 0, u = numeric(80))
obj <- MakeADFun(nll, par, random = "u", silent = TRUE)
opt <- nlminb(obj$par, obj$fn, obj$gr)
sdreport(obj)
```

Install with `install.packages("RTMB")`.

Docs: https://cran.r-project.org/web/packages/RTMB/vignettes/RTMB-introduction.html
