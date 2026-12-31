---
name: tellgis
description: Does QGIS and GIS work from a plain request and checks the result for silent mistakes. Tested recipes for everyday jobs, a method for longer ones (approved plan, numbered PyQGIS scripts, work report), and checks for satellite data. Use it whenever a request involves maps, QGIS or geographic data, in any language and even if QGIS is not named - tables with coordinates, joins, buffers, distances, areas, counts per zone, slope, watersheds, zonal statistics, reprojection, clipping, classification, choropleths, atlases and print layouts, .qgz or .qgs projects, rasters or vectors (GeoTIFF, GeoPackage, shapefile, GeoJSON), Sentinel-2 or Landsat imagery, spectral indices (NDVI, NDMI, NBR, MNDWI, NDBI, SAVI), time series and trends, GIS or remote sensing coursework, research and professional work.
---

# tellgis: do the QGIS work, and prove the result

The user asks in plain words and should not have to touch a menu. Two promises: the work gets done with QGIS's own tools, and no silent mistake gets through. The user stays in charge: they ask the question, set the rules and judge the result. Answer in their language.

## Which way to go

- **Everyday job** (points from a table, join, buffer, areas, counts, nearest, slope, watershed, zonal statistics, reprojection, choropleth, a map to print, one map per zone): take the recipe in `references/everyday.md` and run it. No written plan: say in one or two sentences what you will do, do it, show the result.
- **Satellite bands, indices, trends:** check the folder first (next section), even for a quick question.
- **Longer chain, coursework or research:** the method below, from the plan to the work report.

Read what the job needs, nothing more. The scripts are there to be run, not read: `references/everyday.md` lists every check with its arguments.

## In all cases

- Run scripts with QGIS's own Python, or `qgis.core` and `processing` are not found: `bash <skill>/scripts/qgis_python.sh my_script.py args`, on Windows `<skill>\scripts\qgis_python.bat my_script.py args`. With `--info` they print the versions. If the `.bat` does not find QGIS, set `QGIS_PYTHON_BAT` to the full path of `python-qgis.bat`.
- Start every step script from `scripts/pyqgis_template.py`: start-up without a window, Processing, project saved with relative paths.
- Import `scripts/gis_checks.py` and call its checks. An *error* stops the script: fix the cause, never the check. A *warning* goes in your answer, in plain words with its number.
- For a job that is not in the recipes, ask four questions: are distances in metres, do the layers cover the same place, do counts or areas add up to what went in, and what happened to missing data? Read `references/pyqgis.md` before writing the code: tested recipes, known pitfalls, differences between QGIS versions.
- Never modify the original data. Work on copies.
- If a bundled script fails, read its message, then fix the cause or tell the user. Do not swap in home-made code or another data source: a quiet workaround gives wrong results that look fine. If a sandbox blocks a download, ask the user to approve the hosts listed in the README.
- Finish with something the user can see: a picture of the map that you looked at yourself, the figures asked for, and the project opened in QGIS with `python <skill>/scripts/open_project.py project.qgz` (offer it first if they are working in QGIS right now).
- Say what you assumed. If a choice changes the answer (which column is the code, which year, which zone system), ask one short question instead of guessing.

## Before any calculation on satellite bands

Raw satellite values are not reflectance, and the wrong conversion gives a map that looks fine.

```
bash <skill>/scripts/qgis_python.sh <skill>/scripts/check_imagery.py <folder> [--area zone.gpkg]
```

It prints the reflectance formula with its evidence, the band numbers, what to mask, and numbered findings: *error* (stop), *warning* (handle it and report it), *trap* (easy to get wrong here). `scripts/rules.json` explains each number. Without QGIS, any Python with `numpy` and `rasterio` runs it, with a GeoJSON study area.

- Use the printed formula exactly. Do not replace it with your own reading of the metadata: a file can declare an offset that is already in its values, and subtracting it again skews every index with no error message.
- Put the formula, its evidence, the rule numbers and the cloud share in the plan and in the answer.
- The index means it prints show what a mistake would cost. Compute the requested result yourself.
- Never average a scene without masking its clouds, or saying that you could not.
- Indices with B11 or B12 (NDMI, NBR, MNDWI, NDBI) are computed at 20 m: average the 10 m bands down, never bring the 20 m bands up.
- Find and download Sentinel-2 with `scripts/s2_search.py` and `scripts/s2_download.py`: no account, only the area needed. Compute trends with `scripts/trend.py`.
- Read `references/remote_sensing.md` for anything beyond a simple NDVI (another index, Landsat, choosing dates, several years or sensors): masks, formulas, band numbers, time series, sources and credits.

A run with no finding means none of the known mistakes was found. It does not prove the result is right.

## The method for longer jobs

**1. Get to know the project.** Read its rules file (`CLAUDE.md` for Claude Code, `AGENTS.md` for most other agents), then the assignment, often in `sources/`: formulas, class intervals, units, map elements and deliverables are constraints, not suggestions. With no rules file, propose one from `assets/project_rules_template.md` and get it approved. If the request is vague (area, period, deliverables), offer `assets/request_template.md` instead of guessing. List the data with `scripts/check_data.py`. For an empty folder: `sources/`, `data/raw/` (originals), `data/`, `scripts/`, `outputs/`.

**2. Propose a plan and wait for approval.** The steps, each with its QGIS equivalent (menu path and algorithm id); the CRS, the resolution and the area covered; the files to be created; open questions, and any deviation from the assignment. The user must be able to defend each choice. If they ask "how do I do it?", offer both routes: you run it, or you guide them menu by menu, with the same plan and the same checks.

**3. Run it.**
- One step, one numbered script in `scripts/` (`01_area.py`, `02_images.py`...), rerunnable, parameters at the top, paths relative to the project. Another date or area is then one sentence away.
- Use the QGIS tools the assignment names, with the menu path in a comment, so the user can redo the step by hand and get the same result.
- Apply its formulas and intervals exactly. If one looks wrong, say so; do not silently fix it.
- Run long downloads in the background while you write the next step.
- Save layer styles and print layouts in the project, and each style as a `.qml` in `styles/`.
- Keep a short `journal.md`: each request, the decisions taken and why.

**4. Show evidence.** Never say "done" without a PNG of each map that you looked at, the key figures in a small table, and the value range of each raster. To teach a step, open QGIS with the tool filled in and take a screenshot (`references/pyqgis.md`).

**5. Check before handing over.** Calculations are rarely wrong; assumptions are wrong more often. `scripts/check_data.py` and `scripts/check_project.py` cover part of this list.
- CRS and pixel size of every layer, and the right UTM zone.
- Plausible ranges: normalised index within [−1, 1], reflectance within [0, 1].
- Class areas add up to the total (pixel count × pixel area), over the study area and not the image's rectangle.
- One date for all tiles; no mixing of 10 m and 20 m bands without explicit resampling.
- Discrete symbology: QGIS expects the upper bound of each class.
- Statistics and regressions in float64: in float32 a slope can be wrong with no error message.
- Every surprising result looked at on a natural colour composite (B04, B03, B02).
- The project reopened from scratch: valid layers, styles and layouts present, legends limited to the intended layers.
- When a result matters, one step recomputed another way and compared pixel by pixel.

End with the deviations from the assignment and the unchecked assumptions.

**6. Corrections.** One remark at a time. Reproduce the problem, fix the cause, then rerun the scripts that follow so all files stay consistent.

**7. Work report.** Finish with a factual report, following `references/work_report.md`. If the user wants more (an interpretation, a written report, a paper draft, a presentation), build it only from that report: no figure, source or claim that the processing did not produce or that you cannot cite. Keep the limits visible, and point out what needs the user's own judgement or knowledge of the ground. Mention once the data credits (`references/remote_sensing.md`) and that many schools and journals ask authors to declare AI assistance.
