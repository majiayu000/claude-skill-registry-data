---
name: sceua
description: sceua, an R optimiser running Shuffled Complex Evolution (SCE-UA) in Rust. Use when calibrating a hydrological model in R by global search, or replacing a slow R SCE-UA.
license: CC0-1.0
metadata:
  package: cran:sceua
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("sceua")`. The one function, `sceua()`, minimises an objective inside bounds, so return a loss such as `1 - NSE`.

In 0.1.1, the current CRAN release, the objective's first argument must be named `x`. `function(par) ...` stops with "unused argument". The repository's 0.1.2 changelog lists the fix.

```r
library(sceua)
rain <- rexp(200, 0.2)
sim <- function(p) as.numeric(stats::filter(rain * p[1], p[2], "recursive"))
obs <- sim(c(0.4, 0.8))
nse_loss <- function(x) sum((sim(x) - obs)^2) / sum((obs - mean(obs))^2)
set.seed(1)
fit <- sceua(nse_loss, lower = c(0, 0), upper = c(1, 0.99),
             complexes = 5, pcento = 1e-6, max_evaluations = 10000)
fit$par; fit$value; fit$termination
```

Set the search controls yourself: the defaults are 2 complexes, `pcento = 0.01` and `kstop = 5`, which can stop early. The random seed comes from R, so `set.seed()` makes a run repeatable. `fit$counts` holds the number of model runs and `fit$history` has one row per shuffling loop. A non-finite objective value ends the search with an error, so return a large penalty for failed model runs.

Docs: https://github.com/atsyplenkov/sceua
