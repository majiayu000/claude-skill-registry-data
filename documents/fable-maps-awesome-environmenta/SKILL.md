---
name: fable
description: fable, forecasting models for tsibbles in R. Use when fitting ARIMA, ETS or ARFIMA to many tidy series, especially series with missing values.
license: CC0-1.0
metadata:
  package: cran:fable
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Since 0.5.0 `ETS()` handles missing values, so implicit gaps need only `tsibble::fill_gaps()` and no imputation. The same version adds `ARFIMA()` for long-memory series such as river flow. `ARFIMA()` still fails on missing values: `model()` prints a warning and stores a `<NULL model>`, so look at the mable before you compare accuracy. Its forecasts in 0.5.0 are also biased, because they use only the most recent observations; the fix is on GitHub and not yet on CRAN, so check them against `forecast::arfima()`.

Automatic `ARIMA()` needs the `feasts` package too, and stores a `<NULL model>` without it. With `approximation = TRUE` it could store the wrong specification before 0.5.0, when every final candidate was rejected; refit models that were selected that way. The GitHub documentation runs ahead of CRAN: `TBATS()` and `stream()` for most models are not in 0.5.0.

```r
# install.packages("fable")
library(fable)
library(tsibble)
library(dplyr)

deaths <- as_tsibble(USAccDeaths)
fit <- deaths |> model(ets = ETS(value), arfima = ARFIMA(value))
fit |> forecast(h = 12)
deaths$value[20:22] <- NA
deaths |> model(ets = ETS(value)) |> forecast(h = 12)
```

Docs: https://fable.tidyverts.org
