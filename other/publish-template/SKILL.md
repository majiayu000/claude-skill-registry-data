---
name: publish-template
description: Scaffold a publish workflow (netCDF, OBIS, ERDDAP, or EDI) from CalCOFI data
user_invocable: true
---

# /publish-template

Scaffold a new `publish_{dataset}_to-{format}.qmd` Quarto notebook for publishing CalCOFI data.

**Naming**: `publish_{dataset}_to-{format}.qmd` — dataset only (no provider prefix), and a
HYPHEN in `to-{format}`, e.g. `publish_ichthyo_to-netcdf.qmd`, `publish_ichthyo_to-obis.qmd`.
The `calcofi.target_name` must match the filename stem so `build_targets_list()` wires it up.

## Usage

```
/publish-template {dataset} {portal} [--source-ingest={ingest}]
```

## Arguments

- `dataset`: Dataset or subset identifier (e.g., `ichthyo-cephalopods`, `ctd`, `bottle`, `dic`, `zooplankton`, `seabird`, `mammals`)
- `format`: Target format (`netcdf`, `obis`, `erddap`, or `edi`)

## Options

- `--source-ingest={ingest}`: Source ingest workflow that provides the data (e.g., `swfsc_ichthyo`, `calcofi_bottle`)

## Instructions

When the user invokes this skill:

### 1. Determine template

Select the appropriate template based on `{portal}`:

- **netCDF** → `.claude/skills/templates/publish_netcdf_template.qmd`
- **OBIS** → `.claude/skills/templates/publish_obis_template.qmd`
- **ERDDAP** → `.claude/skills/templates/publish_erddap_template.qmd`
- **EDI** → `.claude/skills/templates/publish_edi_template.qmd`

### 2. Read template and customize

Key substitutions:
- `{{dataset}}` → dataset identifier
- `{{dataset_name}}` → human-readable name
- `{{portal}}` → target portal
- `{{source_ingest}}` → source ingest workflow (e.g., `swfsc_ichthyo`)
- `{{source_parquet_dir}}` → path to source parquet (e.g., `data/parquet/swfsc_ichthyo`)

### 3. Generate the notebook

Write the customized notebook to:
```
publish_{dataset}_to_{portal}.qmd
```

### 4. Portal-specific sections

#### netCDF (whole-dataset CF file)

Reference implementation: `publish_ichthyo_to-netcdf.qmd` (hardest case — full
site → tow → net → occurrence → size/stage-bin nesting).

1. **Overview** — hierarchy diagram, and WHY it is preserved rather than flattened
2. **Setup** — resolve the release with `cc_release_version()`; opt-in `CALCOFI_PUBLISH`
3. **Connect** — read the FROZEN release over HTTPS (`cc_release_parquet()`)
4. **Data integrity** — duplicate keys and orphan children, BEFORE writing
5. **Build the levels** — one data.frame per level, ordered so children are contiguous
6. **Widen effort** — event-level `sample_measurement` → one CF variable per type
7. **Parent index** — `match()` into the parent's ordered key vector
8. **Write** — `nc_level_vars()` / `nc_level_put()` from `libs/publish_netcdf.R`
9. **Verify** — re-open the file; confirm groups, counts, effort length, index range
10. **Double-count demo** — show the inflation factor numerically
11. **Publish** — `cc_netcdf_plan()` / `cc_netcdf_manifest()`

**Five rules, each learned from a real failure:**

- **Read the frozen release, never a serving tree.** The first published CalCOFI
  NetCDF was built from `/share/data/erddap-duckdb/` and shipped a month-old
  snapshot; nothing in the file said so.
- **Verify key uniqueness before joining on a composite.** `obs` has no unique
  natural key — in `swfsc_ichthyo`, 3 rows share
  `(sample_key, taxon_key, life_stage)` with *different* abundance. Only `obs_id`
  is unique. A composite join would have fanned out silently.
- **Carry anomalies, do not launder them.** Orphan children get
  `parent_index = -1`; duplicate and orphan counts go into global attributes with
  a note that they originate upstream. Publishing is not the place to quietly
  normalize a data problem away.
- **Split bins that carry different units.** `body_length` (mm) and `stage`
  (ordinal) cannot share a variable — that is the same mixed-units problem that
  makes the normalized long form un-CF-able.
- **Say what is and is not CF.** Set `cf_scope`. CF defines no feature type for a
  tow → taxon → size-bin hierarchy; claiming blanket CF compliance is false.

**Useful to know:** `ncdf4` exposes no group API (there is no `ncgrp_def`), which
reads as "R cannot write netCDF-4 groups". It can — a slash-separated variable
name (`"net/volume_sampled"`) creates a real group, confirmed with `ncdump` and
`h5dump`.

#### OBIS (Darwin Core Archive)
Following the pattern from `publish_ichthyo_to_obis.qmd`:

1. **Overview** — Dataset, target, DwC mapping
2. **Setup** — Libraries, paths
3. **Load source data** — From release parquet or ingest parquet
4. **Event hierarchy** — Design cruise → station → sample events
5. **Build Event table** — eventID, parentEventID, eventDate, decimalLatitude, decimalLongitude
6. **Build Occurrence table** — occurrenceID, eventID, scientificName, AphiaID, occurrenceStatus
7. **Build ExtendedMeasurementOrFact** — measurementType, measurementValue, measurementUnit (NERC P01/P06)
8. **Write DwC-A files** — event.csv, occurrence.csv, emof.csv
9. **Create meta.xml** — Column-to-DwC term mapping
10. **Create EML metadata** — Title, abstract, contacts, geographic/temporal coverage
11. **Data quality checks** — Event hierarchy, orphan occurrences, summary stats
12. **Package archive** — Zip as DwC-A
13. **Validate with obistools** — `check_eventids()`, `check_fields()`
14. **Upload to GCS**

#### ERDDAP (NCCSV)
1. **Overview** — Dataset, ERDDAP server target
2. **Setup** — Libraries, paths
3. **Load source data** — From release parquet
4. **Subset/filter** — Extract target subset (e.g., cephalopods from ichthyo)
5. **Format for ERDDAP** — Column naming, units, missing values
6. **Generate NCCSV metadata** — Global attributes (title, summary, institution, license, etc.)
7. **Generate variable attributes** — Per-variable: long_name, units, standard_name (CF conventions)
8. **Write NCCSV file** — Header + data in NCCSV format
9. **Generate datasets.xml snippet** — For ERDDAP admin to add to server config
10. **Validate** — Check CF standard names, coordinate conventions, time format
11. **Upload to GCS**

#### EDI (EML + Data Package)
1. **Overview** — Dataset, EDI scope and identifier
2. **Setup** — Libraries, paths, EDI credentials
3. **Load source data** — From release parquet
4. **Prepare data tables** — Clean for distribution (CSV format, UTF-8)
5. **Build EML metadata** — Using `EML` R package or `EMLassemblyline`:
   - Title, abstract, keywords
   - Creator, contact, associated parties
   - Geographic coverage (bounding box)
   - Temporal coverage (begin/end dates)
   - Taxonomic coverage (species list)
   - Methods (sampling, processing)
   - Data table descriptions (columns, types, units)
   - Intellectual rights (CC-BY or CC0)
6. **Validate EML** — `EML::eml_validate()`
7. **Create data package** — Zip data + EML
8. **Upload to EDI staging** — Via EDI API (optional)
9. **Upload to GCS**

#### Download bundles (zip, for people rather than portals)

`publish_to-zip.qmd` (generic over `dataset_key`, no template) writes one zip per dataset per
format (CSV always, Excel wherever every table fits an Excel sheet, `BUNDLE_XLSX_MAX_ROWS` = 1,048,575 data rows, Parquet always) to
`cc_stage_path("publish", "zip")`, uploading to `gs://calcofi-db/publish/zip/` only under
`CALCOFI_PUBLISH_ZIP=true`. Each zip unzips to one folder holding `README.md`, `METHODS.md`,
`CITATION.md`, `CITATION.bib`, `LICENSE.txt`, `datapackage.json`, the tables (`.csv`, one `.xlsx`,
or `.parquet`) and `columns.csv`. Every rule is a tested `calcofi4db` function (`bundle_plan()`,
`bundle_build_tables()`, `bundle_format_decision()`, `bundle_license()`, `bundle_citation()`,
`bundle_datapackage()`, `bundle_field_type()`, `bundle_key_checks()`, `write_bundle()`,
`bundle_manifest_entry()`); change the rule there, not in the notebook.

**`datapackage.json` is a Frictionless Data Package v2** (calcofi4db >= 4.46.0, `CC_PUBLISH_FORMAT`
zip 2), built from the same column dictionary, licence and citation as the other documents, so it
and `columns.csv` cannot disagree. Units are the custom field property `unit`. The release's
`relationships.json` reaches it only through `bundle_key_checks()`: a key is written only where it
holds on the bundle's rows (a cut of the release drops a taxon's parent, a station's source
sample). Three choices were forced by the readers, measured on 2026-12-08 with frictionless-py 5.21
and frictionless (R) 2.0.1: a CSV timestamp declares the strptime format DuckDB writes (a
sub-second or zoned one is written in a fixed format, UTC); `bytes`/`hash` are declared for CSV
only (frictionless-py counts no bytes of a Parquet or workbook); a workbook resource carries both
`dialect.sheetName` and frictionless-py's `dialect.excel.sheet` (it reads no `sheetName`); a
Parquet UUID is `any` and a Parquet integer column with a NULL is `number` (pyarrow → pandas).
The R `frictionless` package reads CSV resources only (it misreads Parquet and xlsx silently).
Check a change with `frictionless validate datapackage.json` on an unzipped bundle. Its
fingerprint's data part is `bundle_table_signatures()` over the exact rows written, not the
release objects, and the zips are byte-reproducible (`bundle_zip()`), so a reused bundle keeps
its name, version and sha256. `publish/zip/manifest.json` is the website's contract and
`release_database.qmd` passes it to `build_dataset_catalog(bundles = )` (`kind = "bundle"`).
Render a worktree against its own calcofi4db with `CALCOFI4DB_DIR=../calcofi4db-<branch>`.

**`METHODS.md` is the provider's text, in git** (2026-12-17 call): `metadata/{provider}/{dataset}/METHODS.md`,
the eight `METHODS_SECTIONS`, a section nobody wrote holding `_To be written by the data provider._`
(never an invented method). `scripts/build_methods_placeholders.R --execute` creates a missing one
from the dataset's `dataset_meta.yml` (each paragraph cites its field) and never rewrites one;
`check_dataset_methods()` stops the publisher when a dataset has none or a section is missing;
`write_bundle(methods = )` refuses a bundle without it; `datapackage.json` lists `README.md` and
`METHODS.md` as non-table resources (`format: md`, bytes and hash; frictionless-py validates them as
text). Its text is part of the bundle's metadata fingerprint, so an edit republishes that dataset's
zips. Providers edit a Google Doc copy: `scripts/sync_methods_drive.R pull --execute`, review the
`git diff`, commit, then `push --execute` (state in the generated `metadata/methods_drive.yml`; an
edit is an export that differs from the export recorded after our own last write, because a Docs
round trip re-spells Markdown: `_x_` becomes `*x*`, `(` and `<` get escaped).

#### Content-addressed, every publisher (calcofi4db >= 4.41.0)

The release's Parquet scheme (`release-objects` skill), applied to published files:
`publish_fingerprint(..., format = CC_PUBLISH_FORMAT[[publisher]])` gives `content_hash`
(identity: data parts + metadata parts + format, never code or version) and `data_hash`
(data alone, so a metadata-only rebuild reads "same data, new file"). Path:
`publish_object_path(publisher, dataset_key, content_hash, file)` →
`publish/{publisher}/{dataset_key}/{hash24}/{file}` (netCDF: `netcdf/{dataset}/{hash24}/`).
The file is named for `since`, the release its content first appeared in; because a file is
built only for new content, everything inside it that names a release names `since`, whose DOI
holds exactly these data. Decide before building: a `content_hash` the previous manifest lists
**exists** (`publish_objects_plan()`, the publishers' `freeze_plan()`): nothing written or
uploaded, `since`/path/bytes/sha256 inherited, only the manifest's `checked_version` moves.
Never delete a published object; history is the chain of per-release manifests
(`publish/{publisher}/releases/{version}/`), as catalogs are for tables. A code fix reaches
users only when `CC_PUBLISH_FORMAT` is bumped (RELEASES.md says so), exactly as a
`CC_PARQUET_WRITER` change does not by itself re-upload a table.

### 5. Join the DAG through the `calcofi:` block — and rebuild only what changed

Never hand-edit `_targets.R`; `build_targets_list()` reads the notebook's front matter. A
publisher depends on **`test_release`** (not `release_database`), so it runs after the release is
tested and promoted and reads the promoted version; its `output:` is one small file only it writes
(a plan or manifest CSV), and `publish_status.qmd` lists it as a dependency so the portal-status
caboose sees its result:

```yaml
calcofi:
  target_name: publish_to_{portal}
  workflow_type: publish
  dependency:
    - test_release
  output: data/{portal}/manifest.csv
```

**The change-detection contract** (calcofi4db ≥ 4.14.0, `R/publish.R`; worked examples in
`publish_to-edi.qmd`, `publish_to-obis.qmd`, `publish_to-netcdf.qmd`). Every release re-renders
every publisher, so each must reuse what did not change — rebuilding exports gigabytes for
nothing and, worse, makes a portal copy look stale when it is not:

- Per dataset, fingerprint what the output is a function of: `publish_data_parts()` over
  `publish_object_signatures()` (remote release objects; a `dataset_key` partition is its own
  `content_hash`, a shared object is scanned once and cached in
  `data/publish/object_signatures.csv` by `content_hash`) or `publish_table_signatures()`
  (tables already materialized, with `via` for a vocabulary); `publish_record_digest()` of the
  `datasets.json` record plus any registry the output carries; `publish_code_parts()` of the
  notebook, its `libs/` helper and the calcofi4db source it calls. Combine with
  `publish_fingerprint()`.
- Never fingerprint the release version, the release's own EML (it names the version), or a
  `distributions`/`registrations` row (the publisher's own status feeding back into its input).
- `publish_decide(fp, prior, outputs)` → reuse (keep the build, stamp `checked_version`) or
  build (store `input_fingerprint = list(hash, parts)` beside the output). A reused output keeps
  the release it was built from as its `version`.
- Upload status is a separate comparison: built `content_hash` vs the hash recorded when the
  portal was last given it (`publish_upload_status()`), surfaced in `publish_status.qmd`.
- Editing any file in the code list rebuilds every dataset once — expected, and the reason to
  land format fixes together.

### 6. Post-release sidecar smoke test

After `release_database.qmd` has published a release to GCS, verify the
`metadata.json` sidecar parses cleanly and covers every table named in
`catalog.json`. The publish workflow consumes both sidecars when
assembling EML / datasets.xml, so a drift between them is a publish
blocker.

```r
librarian::shelf(jsonlite, glue, here, quiet = T)
v <- readLines("https://storage.googleapis.com/calcofi-db/ducklake/releases/latest.txt", warn = FALSE)
base <- glue("https://storage.googleapis.com/calcofi-db/ducklake/releases/{v}")

cat_json  <- fromJSON(file.path(base, "catalog.json"))
meta_json <- fromJSON(file.path(base, "metadata.json"), simplifyVector = FALSE)

cat_tbls  <- cat_json$tables$name
meta_tbls <- names(meta_json$tables)

missing_in_meta <- setdiff(cat_tbls, meta_tbls)
missing_in_cat  <- setdiff(meta_tbls, cat_tbls)

cat(glue("Release: {v}\n"))
cat(glue("catalog.json tables:  {length(cat_tbls)}\n"))
cat(glue("metadata.json tables: {length(meta_tbls)}\n"))
cat(glue("schema_version: {meta_json$schema_version} (expect 1.1)\n"))
cat(glue("missing from metadata.json: {length(missing_in_meta)}\n"))
if (length(missing_in_meta) > 0) cat("  ", paste(missing_in_meta, collapse=", "), "\n")
cat(glue("missing from catalog.json:  {length(missing_in_cat)}\n"))
if (length(missing_in_cat)  > 0) cat("  ", paste(missing_in_cat,  collapse=", "), "\n")
stopifnot(meta_json$schema_version == "1.1",
          length(missing_in_meta) == 0)
```

Abort the publish if either set-diff is non-empty — the
`release_database.qmd` step needs to be re-run to repair the sidecar
before any portal sees stale metadata.

### 7. Present results

Show the user:
- Created file path
- Section outline with TODO markers
- Portal-specific metadata fields to fill
- Target `_targets.R` entry
- Next steps:
  1. Fill in portal-specific metadata (contacts, abstract, etc.)
  2. Customize data subsetting/filtering
  3. Run the notebook to test
  4. Submit to portal
