---
name: gdal
description: GDAL, raster and vector translation, with the unified gdal command. Use when reprojecting, converting, clipping or summarising geospatial files from a shell.
license: CC0-1.0
metadata:
  package: conda-forge:gdal
  version: "3.13.4"
  checked: "2026-12-23"
  example: ran
---

Since 3.11 one `gdal` command covers the work of `gdalwarp`, `gdal_translate` and `ogr2ogr`. The old programs still work.

```sh
gdal raster reproject --overwrite --output-crs EPSG:4326 -r bilinear --of COG in.tif out.tif
gdal raster zonal-stats --overwrite --zones zones.geojson --stat mean --stat count \
  --include-field name dem.tif stats.csv
gdal vector pipeline read places.geojson ! reproject --output-crs EPSG:3857 \
  ! write --overwrite places.parquet
```

`gdal raster zonal-stats` arrived in 3.12. Put the zones in the raster's coordinate system first, because a mismatch gives `nan` with only a warning. Version 3.13 adds vector commands such as `dissolve`, `combine`, `sort`, `update` and `convex-hull`, plus `gdal dataset check` and `gdal driver cog validate`. It also renames `--src-crs` and `--dst-crs` to `--input-crs` and `--output-crs`, still accepting the old names, and removes the `gdal vector geom` path: write `gdal vector buffer`, the form since 3.12.

Commands refuse to replace a file without `--overwrite`. The project still calls this interface provisional, so pin the version in scripts. Parquet needs the separate conda-forge package `libgdal-arrow-parquet`.

Docs: https://gdal.org/en/stable/programs/index.html
