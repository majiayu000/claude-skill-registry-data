---
name: dsem
description: dsem, dynamic structural equation models in R. Use when you estimate lagged causal paths among several time series with missing values, or port dsem 2.x code that passes family as character strings.
license: CC0-1.0
metadata:
  package: cran:dsem
  version: "3.0.0"
  checked: "2026-12-23"
  example: ran
---

Paths are written as arrow, lag and parameter name; reuse a name to share a coefficient. Missing values in `tsdata` are estimated as states, so a forecast is a fit with NA rows appended, read back with `predict()`.

Since 3.0.0 `family` is a named list of family objects matching the columns of `tsdata`, such as `list(wolves = gaussian(), moose = poisson())`. Character strings raise an error. The default is `fixed()`, meaning no measurement error. `gaussian_fixed_sd()`, `lognormal()` and `tweedie()` are also available. Settings go through `dsem_control()`.

```r
library(dsem)
x <- log(isle_royale[, c("wolves", "moose")])
tsd <- ts(rbind(x, matrix(NA, 5, 2, dimnames = list(NULL, names(x)))),
          start = isle_royale$year[1])
sem <- "
  wolves -> wolves, 1, rho_w
  moose  -> moose,  1, rho_m
  wolves -> moose,  1, w_to_m
  moose  -> wolves, 1, m_to_w
"
fit <- dsem(sem, tsd, family = list(wolves = fixed(), moose = fixed()),
            control = dsem_control(quiet = TRUE))
summary(fit)
tail(predict(fit), 5)
```

Install with `install.packages("dsem")`.

Docs: https://james-thorson-noaa.github.io/dsem/
