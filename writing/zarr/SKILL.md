---
name: zarr
description: zarr for R, a native reader and writer of Zarr stores. Use when opening or creating Zarr arrays in R from disk, HTTP or S3 without Python.
license: CC0-1.0
metadata:
  package: cran:zarr
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

This package needs R 4.4 and no Python or compiled Zarr library. It writes Zarr format 3, and reads format 2 stores by presenting them as format 3.

```r
library(zarr)
x <- array(1:400, c(5, 20, 4))
fn <- tempfile(fileext = ".zarr")
z <- as_zarr(x, name = "my_array", location = fn)

z <- open_zarr(fn)                 # also takes an http or s3 location
z$hierarchy()
arr <- z[["/my_array"]]
arr[1:2, 11:16, 3]                 # 1-based, like any R array
arr[1:5, 1, 1] <- NA_integer_      # writes to the store
```

Address arrays by full path starting with `/`. Assigned values must match the stored type, so write `-99L` to an integer array.

Version 1.0.0 took the `zarr_store` class out of the public interface: create and open stores with `create_zarr()`, `as_zarr()` and `open_zarr()`, and copy one with `z$save_to()`. Since 1.0.1 `optimal_chunking()` replaces the deprecated `auto_chunk()`. For coordinates and a CRS, use the companion package geozarr.

Docs: https://r-cf.github.io/zarr/
