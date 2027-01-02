---
name: rpisco
description: rpisco, an R package that downloads and reads PISCO, the Peruvian weather service's gridded rainfall, temperature, evapotranspiration, erosivity and streamflow. Use when you need climate or river data for Peru.
license: CC0-1.0
metadata:
  package: cran:rpisco
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

`pisco_catalog()` lists the 16 datasets with their period, units and size. Take names from it: the README also mentions `tmax_monthly` and other files that the package rejects. Rainfall is monthly or daily to 2025 on a 0.1° grid. Temperature is daily to 2020 or a 1981-2010 climatology.

Call `pisco_download()` first; `pisco_read()` reads the cache and goes online only with `download = TRUE`. Monthly rainfall is 57 MB, daily rainfall 1.5 GB. A failed download returns `NULL` with a message, so check the result.

Two years in `dates` are a range, so `c(1997, 2000)` returns all four years; three or more select only the years you list. `aoi` takes `c(xmin, ymin, xmax, ymax)` or an `sf` object. `pisco_extract()` names its value column `precipitation` for temperature too, and gives climatology layers the date 1970-01-01; rename and number them yourself.

```r
# install.packages("rpisco")
library(rpisco)
pisco_download("monthly")
pr <- pisco_read("monthly", dates = c(1997, 1998),
                 aoi = c(-73, -14.5, -71, -12.5))       # mm/month
cusco <- pisco_extract(pr, points = c(lon = -71.96, lat = -13.53))
annual <- pisco_aggregate(pr, by = "year", fun = "sum")
```

Docs: https://paulesantos.github.io/rpisco/
