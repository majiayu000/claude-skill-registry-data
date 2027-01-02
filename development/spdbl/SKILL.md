---
name: spdbl
description: spDBL, an R emulator for gridded space-time simulator output. Use when replacing an expensive PDE or process model with a fast surrogate, or calibrating its parameters to noisy field data.
license: CC0-1.0
metadata:
  package: cran:spDBL
  version: "1.3.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spDBL")`. The emulator has a closed-form posterior, so fitting needs no MCMC. Inputs are a runs-by-parameters matrix and a list with one runs-by-cells matrix per time step.

```r
library(spDBL)
data("dt_emulation"); d <- dt_emulation
em <- emulator_learn(d$pde_para_train, d$dt_pde_train, Nx = 10, Ny = 10, seed = 1)
pred <- emulator_predict(em, d$pde_para_test, dt_pde_test = d$dt_pde_test)
sqrt(mean(unlist(Map(function(p, y) (p - y)^2, pred, d$dt_pde_test))))
```

`emulator_predict()` here uses the held-out runs' own lagged output to build its autoregressive inputs, so the score is one step ahead. To draw fields at untried inputs with no simulator run, or to calibrate, fit with `emulator_learn(..., covariance = "sigma2R")`; the default covariance is refused. Then call `calibration_prepare()` with lower and upper parameter bounds, followed by `emulator_simulate()` or `calibration_fit()`.

Each field is stored column by column on `Ny` rows and `Nx` columns, row index fastest. Output from `gen_pde()` on a rectangular grid is stored the other way round, so pass it with `Nx` and `Ny` swapped.

`calibration_fit()` needs the suggested package rstan and a C++ compiler.

Docs: https://xiangchen-stat.github.io/spDBL/
