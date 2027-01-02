---
name: edr4r
description: edr4r, an R client for OGC Environmental Data Retrieval servers, returning tibbles and sf. Use when querying stations, points, areas or grids from an EDR endpoint such as the Western Water Datahub.
license: CC0-1.0
metadata:
  package: cran:edr4r
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

The README describes version 0.3.0, which is only on GitHub. CRAN's 0.1.1 lacks `edr_capabilities()`, `edr_supports()`, `edr_instances()` and the `paginate` argument. It also refuses collection ids containing a slash, so the USGS collection "edr/daily" fails; install 0.3.0 with `pak::pak("ksonda/edr4r@v0.3.0")` for that server.

Begin with `edr_collections()`, whose `data_queries` column shows which queries each collection answers, then `edr_parameters()` for codes and units. `edr_locations()` returns an `sf` table, and the column holding the station id differs by collection (`stationId` for SNOTEL, `_id` for RISE). `edr_location()` returns CoverageJSON; flatten it with `covjson_to_tibble()`. Values keep the server's units, given in `unit`.

```r
install.packages("edr4r")
library(edr4r)
client <- edr_client("https://api.wwdh.internetofwater.app")
edr_collections(client)[, c("id", "title", "data_queries")]
sites <- edr_locations(client, "snotel-edr", bbox = c(-106.2, 39.3, -105.8, 39.7))
resp  <- edr_location(client, "snotel-edr", sites$stationId[1],
                      datetime = "2024-03-01/2024-03-05", parameter_name = "WTEQ")
snow  <- covjson_to_tibble(resp)      # snow water equivalent, inches
```

Docs: https://github.com/ksonda/edr4r
