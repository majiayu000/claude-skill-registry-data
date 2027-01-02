---
name: move2
description: move2, an R package for animal tracking data built on sf. Use when reading Movebank files, downloading Movebank or Zenodo tracks, computing speed and distance, or replacing the older move package.
license: CC0-1.0
metadata:
  package: cran:move2
  version: "0.6.0"
  checked: "2026-12-23"
  example: ran
---

Redo any projection made with `mt_aeqd_crs()` before 0.6.0. The default `center = "centroid"` used the wrong datum and moved the centre by up to several hundred metres.

```r
# install.packages("move2")
library(move2)
x <- mt_read(mt_example())
x <- x[!sf::st_is_empty(x), ]        # drop records with no location
xy <- sf::st_transform(x, mt_aeqd_crs(x))
head(mt_speed(x))                    # units attached, m/s
head(mt_distance(xy))
```

A `move2` object is an sf data frame, so sf and dplyr verbs work on it. Track-level attributes sit in a second table, `mt_track_data(x)`. Results carry units; use `units::set_units()` before comparing with plain numbers.

New in 0.6.0: `mt_get_dataset(url)` reads a Movebank Data Repository or Zenodo record from its DOI, and `mt_join_time()` joins another table by nearest time and track. Live studies come from `movebank_download_study()`, which needs a Movebank account stored with `movebank_store_credentials()`. In studies where an animal wore several tags, `mt_read()` may now give a different `track_id` column.

Docs: https://bartk.gitlab.io/move2/
