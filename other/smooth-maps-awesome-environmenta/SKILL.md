---
name: smooth
description: smooth, the ADAM family of state-space forecasting models in R. Use when forecasting intermittent counts or demand, or when code calls is.oes() or stores oes objects.
license: CC0-1.0
metadata:
  package: cran:smooth
  version: "4.5.2"
  checked: "2026-12-23"
  example: ran
---

For series with many zeros give `adam()` an `occurrence` model. Since 4.4.5 it fits that part with `om()`, whose result has classes `om`, `adam`, `smooth` and `occurrence`. Test for it with `is.om()`; `is.oes()`, `is.oesg()`, `oes_old()` and `oesg_old()` were removed in 4.5.0, and stored objects of class `oes` have no forecast, plot or print method any more. `oes()` remains as a wrapper that returns an `om` object. `auto.om()` selects the occurrence type and orders.

With an occurrence model, ask for `interval = "simulated"`. In 4.5.2 the calculated intervals, which `"prediction"` uses for models like the one below, are centred on the wrong value: in our test on 20 such series, the 95% intervals held 29% of later values, against 98% for simulated ones. The unreleased 4.6.0 fixes this.

`initial` has defaulted to `"backcasting"` since 4.3.0, and the default smoother and degrees of freedom changed again later, so information criteria from old versions do not compare with new ones. Pass numeric data to `om()`; a logical vector raises an error. Functions such as `tbats()` described on GitHub belong to 4.6.0, which is not on CRAN yet.

```r
# install.packages("smooth")
library(smooth)

y <- ts(rpois(120, 0.6), frequency = 7)
m <- adam(y, "MNN", occurrence = "odds-ratio", h = 14, holdout = TRUE)
is.om(m$occurrence)
forecast(m, h = 14, interval = "simulated")
```

Docs: https://openforecast.org/adam/
