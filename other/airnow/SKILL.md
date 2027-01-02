---
name: airnow
description: airnow, an R client for US EPA AirNow air-quality readings and forecasts. Use when fetching current AQI, monitor readings or AQI forecasts in the United States, or when get_airnow_conditions warns or fails.
license: CC0-1.0
metadata:
  package: cran:airnow
  version: "0.2.0"
  checked: "2026-12-23"
  example: read
---

Install 0.2.0 or newer. AirNow retired the services behind earlier versions on 30 September 2026. A free key is needed: `set_airnow_key()` sets it for the session, and `AIRNOW_API_KEY` in `~/.Renviron` keeps it.

Use the new names: `get_airnow_observations()` for current readings, `get_airnow_forecasts()` for forecasts in force now, `get_airnow_forecast_history()` for past forecasts and `get_airnow_monitors()` for monitors in a box. The old names warn, and their values can differ because AirNow changed how it matches a place to a reporting area. Forecast history goes by reporting area code, such as "ca064", which `get_airnow_reporting_area()` or the `airnow_areas` table gives you. It returns every lead time, so a day appears several times; `range = 1` keeps the forecast issued the day before. A forecast `aqi` of -1 means the agency gave only a category. `get_airnow_monitors()` returns PM2.5 only unless you name `parameters`, reads times as UTC, and takes `box` as west, south, east, north. A query with no data returns a table with no rows.

```r
install.packages("airnow")
library(airnow)
set_airnow_key("YOUR_KEY")
now  <- get_airnow_observations(zip = "98101")
area <- get_airnow_reporting_area(zip = "94558")
fcst <- get_airnow_forecasts(area = "ca064")
past <- get_airnow_forecast_history(area = "ca064",
                                    start_date = "2026-09-01", end_date = "2026-09-07", range = 1)
mons <- get_airnow_monitors(box = c(-125.39, 45.30, -116.74, 49.17),
                            parameters = c("pm25", "ozone"), verbose = TRUE)
```

Docs: https://briandconnelly.github.io/airnow/
