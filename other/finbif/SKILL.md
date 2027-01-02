---
name: finbif
description: finbif, the R client for the Finnish Biodiversity Information Facility (laji.fi). Use when downloading species records from Finland or opening a FinBIF download file in R.
license: CC0-1.0
metadata:
  package: cran:finbif
  version: "0.10.1"
  checked: "2026-12-23"
  example: read
---

Since 0.10.0 `finbif_occurrence()` expects and returns Darwin Core column names such as `scientificName` and `decimalLatitude`. Code that reads `lat_wgs84` or `date_time` needs `dwc = FALSE`, or new names from `to_dwc()`. Filters keep finbif's own names, for example `coordinates_uncertainty_max` and `date_range_ymd`.

Select `eventDate`, an ISO 8601 string. `eventDateTime` and `samplingEffort` are deprecated and leave in the next release.

`n` defaults to 10 records, so set it, and use `count_only = TRUE` to see the total first. Records with known quality issues or marked unreliable are left out unless you change the filters.

Every query needs a free token in `FINBIF_ACCESS_TOKEN`. `finbif_request_token()` emails it to you. The package's error message names `finbif_get_token()`, which does not exist.

```r
install.packages("finbif")
library(finbif)
# finbif_request_token("you@example.org"), then set FINBIF_ACCESS_TOKEN in .Renviron
flt <- list(date_range_ymd = c("2024-01-01", "2024-12-31"), coordinates_uncertainty_max = 100)
finbif_occurrence("Cygnus cygnus", filter = flt, count_only = TRUE)
finbif_occurrence("Cygnus cygnus", filter = flt, n = 100,
  select = c("scientificName", "decimalLatitude", "decimalLongitude", "eventDate"))
```

Docs: https://luomus.github.io/finbif/
