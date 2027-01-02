---
name: duckdb
description: DuckDB 2.0, an in-process SQL database with a spatial extension. Use when querying Parquet, CSV or GeoParquet from Python, or when 1.x DuckDB code or extensions break.
license: CC0-1.0
metadata:
  package: pypi:duckdb
  version: "2.0.1"
  checked: "2026-12-23"
  example: ran
---

DuckDB 2.0 needs Python 3.11. Extensions are built for one DuckDB version, so run `INSTALL` again after upgrading.

```python
import duckdb
from duckdb import col

con = duckdb.connect()
con.execute("INSTALL spatial"); con.execute("LOAD spatial")
con.execute("SET geometry_always_xy = true")
con.sql("SELECT ST_AsText(ST_Transform(ST_Point(-4.2, 51.1), 'EPSG:4326', 'EPSG:32630'))").show()
rel = con.sql("SELECT 'x' AS s, 2 AS n")
rel.filter(col("s") == "x").fetchall()
rel.to_arrow_table()                      # needs pyarrow
```

Set `geometry_always_xy`, or pass `always_xy := true`. Without one, `ST_Transform` now stops with an error about axis order. With `true`, points are longitude then latitude.

Results of `con.execute()` stream and lose `arrow`, `fetch_arrow_table`, `fetch_record_batch` and `pl`. Their `to_arrow_table()` still works but copies the rows and warns, so use `con.sql(...)` for Arrow and Polars. After `con.execute()`, an unread result makes `con.sql()` fail until you fetch it all or call `con.complete()` or `con.abort()`; another `con.execute()` still runs. In relation expressions a plain string is a value and `col("name")` is a column.

`COPY ... TO 'f.parquet' (FORMAT PARQUET, GEOPARQUET_VERSION 'V2')` writes GeoParquet 2.0. The default writes version 1.

Docs: https://duckdb.org/docs/current/clients/python/overview
