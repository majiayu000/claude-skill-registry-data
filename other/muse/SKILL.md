---
name: muse
description: muse, power, trend and seasonal state-space models with several error sources, in R. Use when a structural model should choose its own Box-Cox power, or handle gaps and outliers in one fit.
license: CC0-1.0
metadata:
  package: cran:muse
  version: "0.1.2"
  checked: "2026-12-23"
  example: ran
---

`pts()` fits the family, and a three-letter `model` names power, trend and seasonality. Power is a number (0 is a log) or `Z` to estimate it. Trend is `N`, `L` local, `D` damped or `G` global. Seasonality is `N`, `D` discrete or `T` trigonometric. `"ZZZ"` selects all three.

The letters differ from ETS notation, where the first is the error. The result shares conventions with the smooth package, so `forecast()`, `accuracy()` and `plot()` work. Missing values need no filling. `outliers = "use"` finds level shifts and spikes; `"select"` is not implemented. Point forecasts are medians on the original scale unless `biasadj = TRUE`. Regressors are the remaining columns of the data after the response. It is on CRAN, although its README still says otherwise. Refit models from 0.1.0, which misestimated the power and the sign of AR terms.

```r
# install.packages("muse")
library(muse)

m <- pts(AirPassengers, model = "ZZZ", h = 12, holdout = TRUE)
m
accuracy(m)
forecast(m, h = 12, interval = "prediction")
```

Docs: https://cran.r-project.org/package=muse
