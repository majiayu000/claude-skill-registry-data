---
name: release-run
description: "Cutting a release with release_database.qmd and test_release.qmd — staging runs (CALCOFI_RELEASE_PREFIX + CALCOFI_TABLES_PREFIX, what a staging run must and must not touch), latest.txt promotion, the RELEASES.md contract and promote_unreleased(), the core_single + gcs_prefix = NA rule for anything rebuilt in con_wdl, EPSG:4326 normalization, NaN coordinates, the depth gates and seafloor ratchet, measured coverage. Load before staging, cutting, testing or promoting a release, or editing a release validation chunk."
---

# Cutting a release

> Moved verbatim out of `CLAUDE.md` on 2026-09-08 so the rules stay in every session's context and the mechanics and incidents behind them load only when needed. `CLAUDE.md` summarizes each rule and names this skill.

## Applied, not prepared: a merged change is not done until a release carries it

**The rule.** A change that alters release content (a notebook, a registry, a sidecar) is done when
a promoted release carries it. Merging it, or writing its `# Unreleased` entry, is preparation. The
same piece of work re-renders the ingest that produces it, proves the staged bytes hold it, and cuts
the release. A release is named for its Pacific date (`vYYYY.MM.DD`, one per day); a change that
misses today's version goes out in tomorrow's, and whoever is told about it is told that version.

**Where the pending work is.** `# Unreleased` in `RELEASES.md` lists every change merged but not yet
in a promoted release, and nothing else: an entry there whose data is not in the staged shards is a
false statement about the next release. Before staging, run

```sh
Rscript scripts/check_staged_shards.R    # exit 0 = every merged change is in the staged bytes
```

It reports (1) any staged table whose row count differs from its committed `manifest.json`, and
(2) any ingest whose notebook changed in git after its target last ran, setting apart a change to the
YAML header only (the release reads it itself) and a held dataset (`in_release: false`).

**Why (2026-12-08).** `RELEASES.md` announced two Farallon changes for the next release: transect
bins under 1 km dropped (#289) and `transect_length` / `transect_area` in `sample_measurement`
(#291). Comments on GitHub told Betty they would "take effect in the next release". The Farallon
ingest had not been rendered since 2026-11-05, so a staging run of v2026.12.07 carried neither, and
nothing failed: the release assembles whatever shards are staged. Re-rendering then hit a second
trap. The committed `manifest.json` came from a render in another checkout, so
`write_parquet_outputs()` judged `sample` and `obs` unchanged and kept the stale Oct 13 files
(64,421 transects where the manifest says 64,147). Check (1) catches that one; check (2) the first.
The fix for stale bytes is to move the stage files aside and render again.

## Staging runs and promotion

There is no test suite or linter in this repo; correctness is enforced by the
`/validate-ingest` checks and the validation chunks inside `release_database.qmd`.
**A staging run must be tested as a staging run.** `test_release.qmd` picks the version
from `data/releases-staging/` when `CALCOFI_RELEASE_PREFIX` is a staging prefix (since
2026-09-04); before that it always read `data/releases/`, so the 2026-08-28 staging run "passed"
by testing the promoted v2026.08.25. A staging run that leaves no `test_results.json` under
`data/releases-staging/<version>/` did not test itself. **And it must not touch the real prefix
either:** the same file's `save_results` chunk hardcoded `ducklake/releases/` in its upload path
while every other path read the env var, so the 2026-09-04 staging test wrote a phantom
`releases/v2026.09.04/test_results.json` to the real bucket (deleted by hand). Before a staging
run, `grep -n '"ducklake/releases' *.qmd` must show only `Sys.getenv(..., "ducklake/releases")`
defaults, never a literal in a path; and after it,
`gcloud storage ls gs://calcofi-db/ducklake/releases/ | grep <version>` must be empty.
**And a staging run must not write the shared content store**: set
`CALCOFI_TABLES_PREFIX=ducklake-staging/tables` alongside the release prefix
(`release_database.qmd` now stops otherwise). Canonical objects are keyed by *row signature*,
and a row-identical re-export is not byte-identical for `obs_ctd_full`, `obs_mets_full` or
`obs`'s CTD/METS partitions, so the 2026-09-04 staging run's uploads into `ducklake/tables/`
replaced 173 of v2026.08.25's objects with different bytes; the real run then server-side
copied those bytes into `releases/v2026.09.04/parquet/` while its catalog described the local
files, and `scripts/verify_release_objects.R` flagged all 173. calcofi4db 4.0.3's
`freeze_plan()` records the copied object's bytes/sha256 (not the local export's) so the
catalog is true either way; the prefix rule is what keeps the store immutable.

`release_database.qmd` promotes `latest.txt` only after `test_release.qmd`'s
consumer-contract query suite passes (it exercises the app/`calcofi4r` query
shapes against the frozen release, so a schema drift that would break a consumer
fails the release rather than the app).

**The client packages are consumers, and their README examples gate the release too**
(`package_examples` chunk, since 2026-09-09). On 2026-09-09 a researcher ran the opening
example of the calcofi4py README against v2026.09.06 and it failed on `sample.datetime_utc`
(the column is `datetime`; the contract suite never reads a README); the calcofi4r README had
drifted to the pre-consolidation schema (`ichthyo`, `casts`, `species_id`) because its chunks
were `eval = FALSE`. Now `../calcofi4r/tests/testthat/test-readme.R` knits `README.Rmd` for
real and `../calcofi4py/tests/test_readme.py` executes every `python` block of `README.md`,
both against the candidate: the packages resolve `"latest"` through `CALCOFI_RELEASE_VERSION`
and the prefix through `CALCOFI_RELEASE_PREFIX` (calcofi4r ≥ 1.24.0, calcofi4py ≥ 0.9.1), so a
staging run tests the staging bucket. The gate runs the sibling checkouts as they are on disk
(`../calcofi4py/.venv/bin/python`, or `CALCOFI_PY`), so **pull both before a release**; a
skipped README test (offline, no README.Rmd) is a failure, not a skip. After promotion the
dispatch table fires `calcofi4r` `pkgdown.yaml` (vignettes execute against the new latest) and
`calcofi4py` `test.yml`. The rule for the packages: an example a reader can copy is a test —
never `eval = FALSE` a README chunk. (The packages' PostgreSQL blocks went with the CTD team's
database, retired 2026-12-19; the gate still blanks `CALCOFI_PG_TEST` for an older checkout.)

**After promotion, run `bash scripts/deploy_consumers.sh`** (the `deploy-consumers`
skill; `test_release.qmd` runs it for you when `CALCOFI_DEPLOY=true`). Since
2026-09-08 its last step also dispatches `render_book.yml` in `CalCOFI/docs`: the
docs book is a release consumer — `libs/pre-render.R` snapshots the *promoted*
release's sidecars at render time — so until it re-renders, calcofi.io/docs
describes the previous release with nothing to say so.


## RELEASES.md is not optional (the database's NEWS file)

`RELEASES.md` at the repo root documents **what changed between database releases and
why** — one `# vYYYY.MM.DD` section per release (no date suffix: the version carries it), newest first, with `# Unreleased`
collecting changes until the next cut. It is uploaded to
`gs://calcofi-db/ducklake/releases/RELEASES.md`, and each version's `RELEASE_NOTES.md`
(what db-schema's "release notes" modal and `calcofi4r::cc_release_notes()` show) is its
section plus a **generated appendix** (tables/rows from `catalog.json`, datasets, the
consumer-contract result, package versions). Before 2026-08-25 `RELEASE_NOTES.md` was a
`paste0()` template whose only live content was row counts; it listed four datasets while
sixteen shipped and named tables retired months earlier.

- **Every change that alters release content adds to `# Unreleased` in the same commit**
  — a schema column, a key derivation, a validation gate, a dataset entering or leaving, a
  data fix. Headings are declarative sentences ("Depth is a coordinate, and it is now
  bounded"), bodies say what was wrong, what is true now, by how much, and which
  provider question it raised; consumer-facing breakage gets a `**Consumers:**` line.
- **The first `##` heading under a version's section is the headline calcofi.io/news and
  `feed.xml` show for that release.** The landing page's `_plugins/news.rb` reads it through
  `scripts/fetch_release.sh` and titles the entry `<version> — <that heading>`; for most
  readers it is the only line of the notes they ever see. So make the first `##` the story of
  the release — the same declarative sentence, and the change that matters most, first.
- **Every version heading is anchored on the rendered page by its version string**:
  `https://storage.calcofi.io/calcofi-db/ducklake/releases/RELEASES.html#v{version}`
  (`scripts/render_md_on_storage.R`'s `add_toc()`, which keeps the heading's old slug as an
  empty `<a id>` beside it). Link a release that way — never the raw `.md` on
  `storage.googleapis.com`. A version that appears only in a section's prose, and not in a
  heading, has no anchor.
- **The rendered page differs from the source in two ways, both generated**
  (`calcofi4db::release_notes_page()`, which `scripts/render_md_on_storage.R` calls for
  `RELEASES.md` and nothing else). An `# Unreleased` section with no entries is left off
  `RELEASES.html`: the heading stays in the markdown, where the release gate needs it, and it is
  back on the page as soon as it has an entry. And each release heading is followed by that
  release's own DOI, read from the folder's `versions.json`: never type a DOI into
  `RELEASES.md`. A release with no line has no `doi` in `versions.json` yet;
  `Rscript scripts/publish_release_notes.R` after Zenodo mints it writes both. To read the
  page before it is published, `Rscript scripts/render_md_on_storage.R --out-dir=DIR
  gs://calcofi-db/ducklake/releases/RELEASES.md` renders it to `DIR` and uploads nothing.
- `release_database.qmd`'s `release_notes_narrative` chunk (before the freeze) renames a
  non-empty `# Unreleased` to the release and **stops the release** if no section for
  `release_version` exists — `calcofi4db::promote_unreleased()`. Do not bypass it by
  writing a one-line section; the packages' `NEWS.md` rule has the same intent.
- Notes are not data. `Rscript scripts/publish_release_notes.R [version | --all]`
  (`calcofi4db::publish_release_notes()`) re-renders and re-uploads `RELEASE_NOTES.md` for
  any version at any time — an edit between the freeze and `test_release`, a correction to
  a promoted version, or the full backfill — without touching parquet, `catalog.json` or
  `latest.txt`. `test_release.qmd` re-publishes the promoted version's notes so the
  appendix carries the validation result.
- A range heading (`# v2026.08.04 – v2026.08.06`) documents several closely spaced
  releases at once; each of those versions' `RELEASE_NOTES.md` says so.


## What the release rebuilds must also be what it uploads

- **All released geometry is tagged `EPSG:4326`**, normalized in
  `release_database.qmd` immediately before the freeze — not left to whatever each
  ingest happened to mint. `ST_Point(lon, lat)` tags `OGC:CRS84` while `ST_Read()`
  over GeoJSON tags `EPSG:4326`; they label the same WGS 84 lon/lat, but **DuckDB
  refuses `ST_Intersects` across differing tags**, so a `sample`→`spatial` join
  errored outright until v2026.08.03. `ST_SetCRS` relabels without transforming.
  Two traps this walked into, both worth remembering:
  - **Normalizing in the connection is not enough.** Most tables are uploaded by a
    GCS server-side copy straight from the ingest bucket and never pass through
    `con_wdl`, so the check passed while the published `grid.parquet` stayed
    `OGC:CRS84`. Any CRS-normalized table must also be exported locally and marked
    `gcs_prefix = NA` so the uploader takes the local copy.

    **This generalizes past CRS: anything `release_database.qmd` rebuilds in
    `con_wdl` must appear in BOTH `core_single` (so a local parquet exists) and the
    `gcs_prefix = NA` list (so the uploader takes it). One without the other either
    ships the ingest's copy or fails the upload.** `dataset` had neither through
    `v2026.08.11`: every ingest writes its own full `dataset` shard, so the registry
    handed the table a `gcs_prefix` and the release copied one arbitrary ingest's
    version — publishing that ingest's row count rather than the release's (one
    dataset was `in_release: false` at the time), **no `dataset_key` column at all**,
    and the *asserted*
    `coverage_temporal`/`coverage_spatial` rather than the values
    `observed_coverage()` measures. Nothing caught it, because every check between
    the build and the freeze reads `con_wdl`, where the table was correct. The
    published bytes are the only thing worth asserting on.
  - **A consumer that coerces one side to match the other will break on the next
    release.** Normalize *both* sides of a spatial join (`db-viz-hex/prep_db.R`).
- **`NaN` is not `NULL`, and it corrupts spatial queries — not just its own row.**
  A `NaN` coordinate survives `IS NOT NULL`, and `ST_Point(NaN, NaN)` returns a
  real non-NULL `GEOMETRY` that survives `geom IS NOT NULL` too. Worse, its
  presence makes `ST_Intersects` return **different counts at different thread
  counts**, dropping valid unrelated pairs: v2026.08.02 shipped 1,590 such rows and
  every spatial join over it silently under-counted by a different amount on every
  machine. `append_sample()` (calcofi4db ≥ 3.4.2) normalizes `NaN`/`Inf` to `NULL`
  before minting geometry, and `release_database.qmd` does the same at release time
  so a fix does not require re-running all 16 ingests. Test `isnan()`/`isinf()`
  explicitly; never trust `IS NOT NULL` for a coordinate.

## Depth is a coordinate; bound it as one

`check_measurement_bounds()` bounds a **value**. v2026.08.14 shipped a CTD cast
with scans at 14,671 m over a 101 m seafloor: the 17,964 dbar `pressure` was
deleted by its bound and the depth derived from it was not, because
`drop_out_of_bounds()` cannot see a coordinate column. (The cast was JRW's
fluorometer test dip from `20-0010NH_CTDFinalQC/db-csvs/orig/`, a superseded
export the tier classifier matched by substring; it now excludes `orig*` and
`uncorrected/` folders — but **not** every subfolder: `20-1104SH`'s
`separate_runs/` holds six casts that exist nowhere else.)

`release_database.qmd`'s `depth_coverage` chunk (calcofi4db ≥ 3.20.0):
- `check_depth_bounds()` — NaN, negative, or beyond **`CC_DEPTH_MAX_M` (6,500 m,
  the `pressure` ceiling)** on `sample`, `obs` and the supplementals **fails the
  release**.
- `add_sample_seafloor()` stamps `seafloor_depth_m` (bilinear GEBCO 2025,
  positive down, land 0, NA outside the raster) on `sample` — the raster is the
  local master at `$CALCOFI_GEBCO_TIF`; consumers get the column, not the raster.
- `check_depth_vs_seafloor()` — each root sample's deepest attributed depth
  against the deepest GEBCO cell within one cell of its position **+ 10 m** is a
  **report and a ratchet** (`DEPTH_SEAFLOOR_OVER_MAX`, only ever down), never a
  delete: 695 of 412,640 root samples fail it and all but the CTD cast are within
  1.2 km, on slopes and canyons with minute-rounded 1949–1975 positions. The
  measurement is fine; the place is imprecise. That is a `questions.csv` row for
  the owning ingest, filed from `/validate-ingest`'s D3 section.


## Coverage is measured, never asserted

**Do not add `coverage_temporal` / `coverage_spatial` to a `dataset_meta`
block.** `calcofi4db::observed_coverage()` measures both from the assembled core
in `release_database.qmd`'s `dataset_coverage` chunk, writes them into the
release `dataset` table and into `metadata.json` as
`coverage_temporal_observed` / `coverage_spatial_observed` / `coverage_bbox`,
and `scripts/build_workflows_index.R` puts them on the calcofi.io/workflows
cards.

A hand-written extent is authored once while the data grows underneath it. At
`v2026.08.06` seven of fifteen were wrong: `cce-lter_zoodb` claimed data through
2021-05 that ends 2015-04, `calcofi_phyllosoma` stopped a year short of its own
rows, `calcofi_bottle` was a month late at the start, and three said `"present"`
while stalling in 2019, 2022 and 2023. `ingest_calcofi_ctd-cast.qmd` had already
been hand-corrected twice and was stale again.

**One exception remains, and it carries a comment saying why.**
`calcofi_phytoplankton` is region-pooled — real coordinates, zero datetimes — so
it asserts `coverage_temporal` only and measures the spatial half like everyone
else. (`cdfw_dungeness-crab` was the second; both its keys were deleted when it
entered the release on 2026-08-14, exactly as this rule said to.) If you add
another, the bar is "the data provably cannot answer", not "I know the answer".

The measurement is honest about what it finds, which means it surfaces
coordinate bugs the prose hid — `calcofi_mets` measures `125.8°W–124.9°E` (a
dropped minus sign) and `swfsc_ichthyo` reaches latitude `0.0` (null island).
Fix those at the source; do not paper over them by re-asserting a tidy bbox.


