---
name: chirps
description: chirps, an R client for CHIRPS rainfall and CHIRTS temperature grids from the Climate Hazards Center. Use when getting daily rainfall or temperature for points, polygons or rasters in R, or updating chirps 1.x scripts.
license: CC0-1.0
metadata:
  package: cran:chirps
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

From 2.0.0 the default is CHIRPS v3, which gives different daily values from v2. Use `version = "2.0"` to match older work; v2 ends with December 2026 data. Fetch again three kinds of 1.x result. Values were paired with the wrong dates for several points given as `sf`, geojson or `SpatVector`, and in `get_chirts()` also as a data frame. `get_chirps()` used only the first of several `sf` polygons. `get_chirts()` returned rainfall for a `SpatRaster` or `SpatExtent`.

`get_chirps()` is rainfall in mm and `get_chirts()` is temperature in °C. CHIRTS-daily stops in 2016, so pass `product = "CHIRTS-ERA5"` for later years. Polygons are averaged over their cells, and `operation = 4` sums the cells instead. Keep requests inside each product's period, because the server blocks addresses that ask for many missing files. For maps, `get_chirps_raw()` returns a `terra` raster with one layer per day.

```r
# install.packages("chirps")
library(chirps)
lonlat <- data.frame(lon = c(-55.0281, -54.9857), lat = c(-2.8094, -2.8756))
dates <- c("2024-01-01", "2024-01-05")
rain <- get_chirps(lonlat, dates)                       # v3, daily, mm
old  <- get_chirps(lonlat, dates, version = "2.0")
tmax <- get_chirts(lonlat, dates, var = "Tmax", product = "CHIRTS-ERA5")
data("tapajos", package = "chirps")
area <- get_chirps(tapajos, dates)                      # polygon means
grid <- get_chirps_raw(dates = dates)
```

Docs: https://docs.ropensci.org/chirps/
