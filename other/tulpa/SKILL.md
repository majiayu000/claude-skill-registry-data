---
name: tulpa
description: tulpa, an R engine for Bayesian hierarchical models with spatial and temporal effects. Use when fitting ICAR, BYM2, NNGP, SPDE or AR(1) terms and choosing between nested Laplace and MCMC without INLA or Stan.
license: CC0-1.0
metadata:
  package: cran:tulpa
  version: "0.7.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("tulpa")`. For areas, name the grouping column in the formula with `spatial(region)` and describe the structure in the separate `spatial =` argument. For points, leave that term out and pass `spatial = spatial_gp(~ lon + lat)` or `spatial_spde()`.

```r
library(tulpa)
K <- 25; W <- matrix(0, K, K)
for (i in 1:K) { j <- i %% K + 1; W[i, j] <- W[j, i] <- 1 }
set.seed(1); d <- data.frame(x = rnorm(400), region = factor(sample(1:K, 400, TRUE)))
d$y <- rbinom(400, 1, plogis(0.8 * d$x + sin(2 * pi * as.integer(d$region) / K)))
fit <- tulpa(y ~ x + spatial(region), data = d, family = "binomial",
             spatial = list(type = "icar", adjacency = W), mode = "nested_laplace")
summary(fit)
predict(fit, newdata = data.frame(x = c(-1, 1)), type = "link", se.fit = TRUE)
```

`mode = "auto"` picks a sampler or a Laplace method and records why in `summary(fit)$inference`. Variational modes run only when named. Families are strings such as `"neg_binomial_2"`; `family_names()` lists them. The summary prints a reliability verdict, so check it before using the intervals. `predict()` holds area, time and group effects at zero, so the example gives the same value in every region; it adds the spatial field only for point models.

CRAN has 0.7.5 while GitHub is at 0.8.0, whose `pathfinder()` has different arguments and output. Occupancy and abundance likelihoods live in the companion package tulpaObs. The authors call the interface experimental.

Docs: https://gillescolling.com/tulpa/
