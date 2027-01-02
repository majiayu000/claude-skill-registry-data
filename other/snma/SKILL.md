---
name: snma
description: SNMA, an R package for animal movement along stream networks. Use when measuring in-stream distance, linear home range or movement over time for tagged fish, turtles or other animals in branching streams.
license: CC0-1.0
metadata:
  package: cran:SNMA
  version: "0.1.8"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("SNMA")`. Distances follow the stream centre line and come back in metres.

```r
library(SNMA)
net <- prep.data(l = stream.line, freq = 1, nodes = nodes)
pts <- data.frame(lon = animal.points$lon.raw, lat = animal.points$lat.raw,
                  id = animal.points$id, date.time = animal.points$date.time)
movements(data = net, coords = pts, downstream.node = 1, date.time.name = "date.time")
dist.over.time(data = net, coords = pts, units = "days", time.diff = 1, diff.max = 3)
```

Keep the line, the nodes and the animal points in decimal degrees. The line is an sf object with two columns, an integer segment id and the geometry, and every place where segments meet or end needs a node numbered from 1.

Remove braided channels before running; with loops the distances are wrong. `prep.data()` prints the median and maximum point spacing per segment, and a large gap between them means points are out of order. `freq` is the spacing in metres, so raise it for long networks to save time.

`space.use` is the length of stream visited, counted once. `cumulative.dist` counts repeat travel.

Docs: https://cran.r-project.org/package=SNMA
