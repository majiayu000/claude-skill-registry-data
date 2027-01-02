---
name: sjsdm
description: sjSDM, an R package for fast joint species distribution models on CPU or GPU. Use when modelling many species with associations, or when an sjSDM script sets up Python or reloads a model saved before 1.1.0.
license: CC0-1.0
metadata:
  package: cran:sjSDM
  version: "1.1.0"
  checked: "2026-12-23"
  example: read
---

Version 1.1.0 runs on the R `torch` package. Python, conda and reticulate are gone: `install_sjSDM()` takes no `version` or `conda` argument and only downloads libtorch. `torch` has no libtorch build for Linux on ARM, where the install stops. Set `device = "gpu"` for CUDA or `"mps"` on Apple silicon.

Every result changes. The default optimizer is `Adam()`, `anova()` was reworked, and the default association rank is lower when species outnumber a fifth of the sites. Use `sjSDMControl(optimizer = RMSprop())` to approach old fits. Models saved with 1.0.7 or earlier must be refitted.

New terms go inside the environmental formula: `NN()` for a non-linear block and lme4 bars such as `(1 | plot)` for random effects. A covariate may appear in the linear part or in `NN()`, never both. `sjSDM_cv()` rejects either term.

```r
install.packages("sjSDM")
library(sjSDM)
install_sjSDM()                       # once, downloads libtorch
com <- simulate_SDM(sites = 100, species = 10, env = 3)
fit <- sjSDM(Y = com$response,
             env = linear(data = com$env_weights, formula = ~ X1 + NN(X2 + X3, hidden = c(10, 10))),
             family = binomial("probit"), iter = 50L)
coef(fit)                             # linear part only
getCor(fit)                           # species associations
```

Docs: https://cran.r-project.org/web/packages/sjSDM/vignettes/sjSDM_Introduction.html
