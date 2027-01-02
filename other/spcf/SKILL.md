---
name: spcf
description: spCF, an R package for fast multiscale spatial and space-time regression. Use when kriging is too slow for tens of thousands of points, or when downscaling aggregate data or separating coarse and fine spatial pattern.
license: CC0-1.0
metadata:
  package: cran:spCF
  version: "0.2.2.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spCF")`. Fitting takes two calls: `cf_lm_hv()` chooses the spatial scales by holdout validation, then `cf_lm()` fits and predicts using that result.

```r
library(spCF); library(sp); data(meuse); data(meuse.grid)
y <- log(meuse$zinc); coords <- meuse[, c("x", "y")]
hv <- cf_lm_hv(y = y, x = meuse["dist"], coords = coords)
mod <- cf_lm(y = y, x = meuse["dist"], x0 = meuse.grid["dist"], coords = coords,
             coords0 = meuse.grid[, c("x", "y")], mod_hv = hv)
mod
head(mod$pred0)
```

`pred0` holds the mean and SD at new sites. The SD covers a new observation by default; pass `se_type = "mean"` for uncertainty in the mean alone. `predict(mod, x0 =, coords0 =, probs =)` works later without the training data.

The same pairs exist for counts and other families (`cf_glm_hv()`, `cf_glm()`, with `negbin()` for overdispersion), for space-time data (`cf_dglm_hv()`, `cf_dglm()` with `time` and `time0`) and for downscaling (`cf_downscale_hv()`, `cf_downscale()`). `sp_scalewise()` extracts pattern within a bandwidth range.

Docs: https://github.com/dmuraka/spCF
