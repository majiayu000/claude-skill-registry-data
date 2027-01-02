---
name: finn
description: FINN, an R forest gap model whose processes can be neural networks, fitted by gradient descent in torch. Use when simulating stand dynamics or calibrating a forest model on inventory data.
license: CC0-1.0
metadata:
  package: cran:FINN
  version: "0.2.0"
  checked: "2026-12-23"
  example: read
---

Fitting covers growth, mortality, regeneration and competition jointly. Each is a `createProcess(formula, func)`; `createHybrid()` puts a neural network in its place. FINN needs the `torch` backend, installed once with `torch::install_torch()`. That backend has no Linux arm64 build.

0.2.0 changed defaults, so results differ from 0.1.0: regeneration is now `regeneration_capped`, deaths are exact binomial draws, and the mortality limits are 0.001 and 0.999. In `fit()`, use `loss_weights`, `loss_recruit` and `loss_family`, and put optimizer settings in `control = finnControl()`. The `growth` column is a mean annual relative rate unless you set `finn(growth_rate = "period")`. With `init_cohort`, the patch count comes from the cohorts and `fit(patches = )` is ignored.

```r
library(FINN)
Nsp  <- max(fia_obs_dt$species)
init <- makeInitCohorts(fia_init_trees, Nspecies = Nsp)
m <- finn(N_species = Nsp, recruits_dbh = 12.9,
          growth_process    = createProcess(~ temp + prec, growth),
          mortality_process = createProcess(~ temp + prec, mortality))
fit(m, data = fia_obs_dt, env = fia_env_dt, init_cohort = init, epochs = 300L,
    batchsize = 40L, patches = 4, patch_size = 0.06, plot_progress = FALSE)
sim <- simulateForest(m, env = fia_env_test,
                      init_cohort = makeInitCohorts(fia_init_test, Nspecies = Nsp))
plot(sim)
```

Docs: https://finnverse.github.io/FINN/articles/A-Introduction_to_FINN.html
