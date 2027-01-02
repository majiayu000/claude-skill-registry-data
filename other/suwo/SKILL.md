---
name: suwo
description: suwo, one R interface to wildlife photos, sounds and video in GBIF, iNaturalist, Macaulay Library, WikiAves and Xeno-canto. Use when collecting labelled media of a species to train or test a classifier.
license: CC0-1.0
metadata:
  package: cran:suwo
  version: "0.2.2"
  checked: "2026-12-23"
  example: ran
---

Each `query_*()` function returns a table with the same 14 columns, so results from several sources stack with `merge_metadata()`. The same photo often sits in both GBIF and iNaturalist, and `find_duplicates()` misses most of these because iNaturalist results have no country. For the species below it flagged 5 pairs where about 300 photos were shared. Match on the photo number in `file_url`, and keep all media from one observation (`key`) on the same side of a training and test split. iNaturalist results include unconfirmed identifications, and `verifiable` and `identified` have no effect in 0.2.2, so filter on `quality_grade` from `all_data = TRUE`. Beyond 10,000 observations iNaturalist refuses further pages and suwo drops them without a warning.

State `format` every time, because it defaults to `"image"`; `query_xenocanto()` is sound only and has no such argument. Put a Xeno-canto key in the environment variable `xc_api_key`. For WikiAves run `access_wikiaves()` first, which opens a visible Chrome or Chromium window to pass the site's bot check. Macaulay needs a CSV that you export from its website, passed in `files`. GBIF, iNaturalist and the table functions need no account. Media keep their owners' licences: use `all_data = TRUE` to see the extra source fields, and check the terms before publishing. `download_media()` saves the files named in the table to `path`.

```r
# install.packages("suwo")
library(suwo)
photos <- query_inaturalist(species = "Phaethornis anthophilus", format = "image")
head(photos[, c("repository", "date", "latitude", "longitude", "file_url")])
# download_media(photos[1:20, ], path = "media")
```

Docs: https://docs.ropensci.org/suwo/
