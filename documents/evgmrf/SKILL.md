---
name: evgmrf
description: evgmrf, an R package for extremes on a grid with smoothly varying GEV or GPD parameters. Use when mapping return levels from gridded rainfall or temperature maxima, or from climate model output.
license: CC0-1.0
metadata:
  package: cran:evgmrf
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("evgmrf")`. It suits data on a grid or an adjacency graph; the same author's evgam uses smooths of coordinates for scattered stations. Supply an array of block by grid row by grid column.

```r
library(evgmrf)
data(COorder)
z <- COorder$prcp[1:20, 1, 1:16, 1:14]   # 20 annual maxima on a 16 x 14 grid
m <- evgmrf(z, family = "gev")
summary(m)
rl100 <- predict(m, prob = 0.99)         # 100-year level
str(rl100)
```

`prob` is the non-exceedance probability, so 0.99 on annual maxima gives the 100-year level. `predict(m)` returns the log scale and a transformed shape; ask for `type = "response"` to get the scale and shape.

`family = "gpd"` expects excesses with the threshold already subtracted. `family = "poisgpd"` takes the raw values and needs `args = list(nper =, u =)`. For irregular areas, pass a matrix with one column per area and the adjacency matrix `W`. The default model is `"icar"`; `"bym2"` and others are listed in `?model.evgmrf`.

Docs: https://cran.r-project.org/web/packages/evgmrf/evgmrf.pdf
