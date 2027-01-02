---
name: cito
description: cito, neural networks with R formula syntax for ecological data. Use when fitting a dnn(), an image cnn() or a mixed-data mmn() in R, or when old cito models fail to load after an upgrade.
license: CC0-1.0
metadata:
  package: cran:cito
  version: "1.2.1"
  checked: "2026-12-23"
  example: read
---

Install the backend once with `torch::install_torch()`; it supports x86-64 Linux, Windows and macOS, and refuses on ARM Linux.

Version 1.2 changed several things. Use `loss = "cross-entropy"` for classes; `"softmax"` is deprecated. Models fitted with 1.1 or earlier are rejected and must be refitted. `summary()` reports importance from accumulated local effects by default; pass `importance = "permutation"` for the earlier measure, now given as a relative increase in error. `cnn()` accepts image folders or, through `raster_patches()`, windows cut from a GeoTIFF, and `mmn()` joins images with tabular data. In a formula, `e(Site)` makes an embedding for a random-effect-like factor and `fe(Temp)` adds a linear effect.

```r
# install.packages("cito"); torch::install_torch()
library(cito)

fit <- dnn(Species ~ ., data = iris, loss = "cross-entropy", epochs = 30L,
           verbose = FALSE, plot = FALSE)
predict(fit, iris, type = "class")
summary(fit)
```

Docs: https://citoverse.github.io/cito/
