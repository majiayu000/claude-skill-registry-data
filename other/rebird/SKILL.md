---
name: rebird
description: rebird, the R client for the eBird API. Use when you need recent or single-day bird sightings, hotspots, species lists or checklists for a region or point in R.
license: CC0-1.0
metadata:
  package: cran:rebird
  version: "1.4.0"
  checked: "2026-12-23"
  example: read
---

The API serves recent sightings: `back` reaches 30 days at most, and `ebirdhistorical()` returns one date at a time. For full history, request the eBird Basic Dataset and filter it with `auk`.

Use 1.4.0 or newer. It calls version 2 of the API at `api.ebird.org`, and 1.3.0 called an address that fails with certificate errors on some systems. `ebirdhotspot()` and `ebirdloc()` now stop with an error, so use `ebirdregion()`, which takes a region code or a hotspot id such as `"L196159"`. `ebirdregioncheck()` stops too; its replacement is `ebirdregioninfo()`. `ebirdhistorical()` ignores `limitToHotspots` and warns. `ebirdchecklist()` is new and returns one checklist by its id.

Species arguments take eBird codes. `species_code()` converts a scientific name offline, using the 2026 taxonomy. Every API call needs a free key from https://ebird.org/api/keygen in the `EBIRD_KEY` environment variable, or passed as `key =`.

```r
install.packages("rebird")
library(rebird)
# EBIRD_KEY=... in .Renviron
btbw <- species_code("Setophaga caerulescens")       # "btbwar"
ebirdregion(loc = "US-NY", species = btbw, back = 7)
ebirdgeo(lat = 42.45, lng = -76.50, dist = 10, back = 7)
ebirdhistorical(loc = "US-NY-109", date = "2026-05-10")
```

Docs: https://docs.ropensci.org/rebird/
