---
name: to-excel
description: "Put any table into a clean Excel file. Works on schedules on drawing sheets (door, window, room, finish, fixture, equipment), tables in a PDF, screenshots, phone photos of a table, or a messy spreadsheet. One row per item, the columns as on the source, numbers as real numbers, a Source column, empty cells left empty and unreadable cells marked \"?\". Also saves a phone-size picture of each sheet. Use when the user types /to-excel, or says \"put this schedule in Excel\", \"extract the door schedule\", \"turn this table into a spreadsheet\", \"schedule to xlsx / csv\", \"clean up this Excel\", or hands over a table image or PDF."
license: MIT
metadata:
  title: "To Excel"
  summary: "Put the tables on a drawing, PDF or photo into a clean Excel file"
  discipline: "construction-admin"
  tags: "Schedules, Documentation"
---

# to-excel

Any table in, clean `.xlsx` out. The source wins over common sense: copy what is
printed, never what is likely.

## The one rule

Never fill a cell you cannot read. Empty on the source means empty in Excel.
Unreadable means `?`. A believable number that is not on the page is worse than
a `?`.

## What you need

- The file: PDF, image (png, jpg, heic converted, screenshot), xlsx, xls or csv.
- Python with `openpyxl`, `Pillow`, `playwright` (and `pymupdf` for PDFs). Install
  only what is missing.

Scripts are in this skill's `scripts/` folder. Call them by full path.
Work in a folder `<file name>-excel/` next to the input.

## Steps

### 1. Look at the source (script)

```
python scripts/look.py "<file>" "<out>/work"
```

- PDF: page pictures, the text layer, and PyMuPDF's own table guess per page
  (`pNN_tables.json`, plus a close-up `pNN_tableK.png` of each table). The text
  layer is exact; use it for the words, and the picture to check rows and columns.
- Image: `overview.png` plus enlarged parts `zoom_NN.png` so small text is readable.
- Spreadsheet: `cells.txt`, every filled cell with its address and merged ranges.

### 2. Find every table

Open the overview or page pictures. List every table you see (title as printed,
where it is). A drawing sheet often has more than one (for example a fixture
schedule and a room schedule). Do all of them unless the user named one.

### 3. Read each table row by row

Use the enlarged parts. For each table write down:

- **Headers** exactly as printed. Join headers broken over lines ("Unbounde / d
  Height" is `Unbounded Height`). Keep the source's column order. Do not rename
  columns to a standard. Do not drop a column, even an empty one.
- **Rows**: one per item, every cell copied as printed: `3'-0"` stays `3'-0"`,
  `HW-1` stays `HW-1`, `108.1` stays `108.1`. Empty cell = `""`. Cell you cannot
  read = `"?"`. Unsure about one character? Use `?` for the whole cell, and say
  which in `notes`.
- **Not items**: group headings inside a table (like a room name above its
  rows) become a column (name it after what it is, e.g. `Room`), filled on each
  row under it. Totals rows ("Grand total: 60") are not items: put them in
  `totals_on_source` so the script checks them.
- **Source**: short, e.g. `A101 p4` (sheet number and PDF page), or the file name
  for a photo. If the user told you where the table came from, use that.
- **Number columns**: columns where every filled cell is a plain number (counts,
  quantities, areas). Put a unit column in `unit_columns` when the cells carry the
  same unit ("915 SF"). Never make IDs or marks numbers (room `108.1`, mark `101`).
  Feet-and-inches and fractions stay text.

Count the rows on the source and in your list. They must match.

### 4. Write `tables.json` and build (script)

```json
{"source_file": "A101-schedules.png",
 "tables": [{"name": "Fixture Schedule", "title": "Fixture Schedule - Retail Space 108",
             "source": "A101 p4",
             "headers": ["Type Mark", "Family and Type", "Category", "Count", "Comments"],
             "rows": [["FX-00", "Checkout - Cash Wrap: 144\" x 96\"", "Specialty Equipment", "1", ""]],
             "number_columns": ["Count"], "unit_columns": {},
             "totals_on_source": {"Count": "60"}, "notes": []}]}
```

```
python scripts/write_xlsx.py "<out>/tables.json" "<out>/<file name>.xlsx"
python scripts/xlsx_preview.py "<out>/<file name>.xlsx" "<out>/preview"
```

The workbook gets one sheet per table: bold frozen header, filter, widths set,
`?` cells in yellow, a Source column, and a `Notes` sheet with the checks.
The preview makes a 1080 x 1920 picture of each sheet.

### 5. Check

- If a printed total does not match the sum, find the row you misread. Fix it,
  rebuild. Never change a cell just to make the total work: if the source itself
  does not add up, say so.
- Open each preview PNG. Check 3 rows against the source by eye, first, middle
  and last.

### 6. Reply

Short: path to the `.xlsx` and preview PNGs; per table the row count, the total
check result, and every `?` cell with why; anything odd on the source.

## Do not

- Do not invent, round, convert units, or expand abbreviations.
- Do not merge or split columns the source did not.
- Do not add a totals row as an item.
- Do not trust a table finder blindly: it can shift cells. Check against the picture.

## If a helper script can't run

In the Claude app the sandbox may not have Playwright, Chrome or PyMuPDF. If a script in `scripts/` fails for that reason, do not stop: try `pip install` once, and if that fails, do the same step yourself with what is there (read the PDF with pypdf or pdfplumber, write the file with python-pptx or openpyxl, or read the picture directly). Skip any preview picture that needs a browser. Always deliver the main result, the .xlsx, and say in one line which optional step was skipped.
