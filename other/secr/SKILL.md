---
name: secr
description: secr, an R package for spatially explicit capture-recapture. Use when estimating animal density from trap, camera or DNA detections at known locations, or when mask rasters stop working in secr 5.6.
license: CC0-1.0
metadata:
  package: cran:secr
  version: "5.6.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("secr")`. Since 5.6.1 it no longer supplies `rast()` or `raster()`. Load terra or raster yourself before converting a mask or density surface; `nedist()`, `randomHabitat()` and `addCovariates()` with raster input need those packages installed too.

```r
library(secr)
library(terra)
fit <- secr.fit(captdata, buffer = 100, trace = FALSE)
predict(fit)      # D, g0, sigma
region.N(fit)     # expected and realised N in the mask
m <- make.mask(traps(captdata), buffer = 100)
covariates(m) <- data.frame(d = m$x)
rast(m, covariate = "d")
```

`D` is animals per hectare and coordinates are metres, so project longitude and latitude first. Set `buffer` to about four times `sigma`; too small a buffer inflates density.

In 5.6.0, sighting models fitted with `chatmethod = "analytic"` refit with the new c-hat, so their standard errors can differ from earlier versions. User density functions (`details$userDfn`) that return the wrong dimensions now stop, where they used to give wrong densities.

Docs: https://www.otago.ac.nz/density/
