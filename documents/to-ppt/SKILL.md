---
name: to-ppt
description: "Turn a drawing set PDF into a clean, easy-to-read PowerPoint. Cover slide with the project name, a sheet list (sheet number, title, PDF page), then one slide per sheet with a picture of the sheet, a short plain-English summary, its PDF page number and the other sheets and details it points to. Use when the user types /to-ppt, or asks to \"make a deck / PowerPoint / slides from this drawing set\", \"turn these drawings into a presentation\", \"summarize this set sheet by sheet\", or drops an architecture drawing PDF and wants slides."
license: MIT
metadata:
  title: "To PPT"
  summary: "Turn a drawing set PDF into an easy-to-read PowerPoint, sheet by sheet"
  discipline: "construction-admin"
  tags: "Documentation, Presentation"
---

# to-ppt

Drawing set PDF in, clean `.pptx` out. Every fact on a slide must come from the page.

## The one rule

Never invent a sheet, a title, a note or a reference. If you cannot read it, write
`not readable`. If a sheet number is used on more than one page, show it as it is
and say so. A wrong slide is worse than a short one.

## What you need

- The PDF path. If the user gave none, use the only PDF in the folder, or ask.
- Python with `pymupdf` and `python-pptx`. Check first:
  `python -c "import pymupdf, pptx"`. Install only what is missing:
  `pip install pymupdf python-pptx`.

Scripts live in this skill's folder (`scripts/`). Call them by full path.
Work in a folder named `<pdf name>-ppt/` next to the PDF.

## Steps

### 1. Read the set (script)

```
python scripts/pdf_facts.py "<set.pdf>" "<out>/work"
```

It writes, per page: `pNN.png` (whole sheet), `pNN_title.png` (title block close-up),
`pNN_refs.png` (close-ups of every callout it found, numbered), `pNN.txt` (all text),
and `facts.json` with the biggest text on each page (usually the sheet number,
title and project name) and the callout candidates (sheet-like tags such as `A301`
with the small number next to them).

### 2. Look at every page yourself

For each page, open `pNN_title.png` and `pNN.png`, and `pNN_refs.png` if it exists.
Write down:

- **Sheet number and title**, exactly as printed in the title block.
- **Project name** (from the title block, once for the set).
- **Summary**: 2 to 3 short lines, plain words, what the sheet shows (which floor or
  area, what kind of drawing, anything on it like a schedule or legend). No guesses
  about design intent. Max about 40 words.
- **References**: what this sheet points to. Use the callouts in `pNN_refs.png` and
  the text. Keep only real callouts you can see (section marks, elevation marks,
  detail bubbles, "see sheet" notes). Drop wall tags, door tags, room numbers and
  keynotes even when they look like sheet numbers (for example `P02`, `CW08`).
  For each one write: kind + number + sheet, e.g. `Section 1 on A301`,
  `Elevations 1-4 on A405`, `Detail 5 on A501`. Name the kind only when the
  symbol makes it clear; otherwise write `Marks 1-2 on A201`.
  Keep the list short enough to read on a phone:
  - Group repeats into one line, and group the same kind on sheets in a row:
    `Sections 1-2 on A302 to A307`, not six lines.
  - Each line under about 34 characters. At most 6 lines on the slide.
  - Then look each sheet up in this set. If it is here, end the line with
    `, page N`. Do not write "not in this set" on every line. Instead set
    `refs_note` for the slide: `None of these sheets are in this set`, or, when
    some are, `Sheets with no page are not in this set`.

Do pages in order. Do not skip one because it looks like the one before.

### 3. Write `deck.json`

```json
{
  "project": "Snowdon Towers 2.0",
  "subtitle": "Drawing set, 14 pages",
  "source_pdf": "set.pdf",
  "notes_for_cover": ["Sheet A101 is used on pages 2, 3 and 4"],
  "sheets": [
    {"page": 1, "number": "A100", "title": "Parking Deck Floor Plan",
     "image": "work/p01.png",
     "summary": "Plan of the parking deck ...",
     "refs": ["Marks 1-2 on A201", "Section 1 on A301", "Sections 1-2 on A302 to A307"],
     "refs_note": "None of these sheets are in this set",
     "notes": "anything you could not read"}
  ]
}
```

Order sheets by PDF page. `refs` can be empty: then the slide says
`No references to other sheets found`.

### 4. Build the deck (script)

```
python scripts/build_pptx.py "<out>/deck.json" "<out>/<pdf name>.pptx"
```

Fixed clean design, 16:9: cover, sheet list (splits over two columns or more
slides when long), one slide per sheet (big picture left; sheet number, title,
PDF page, summary and references right). A reference list longer than 6 lines
is cut with `+ N more` and the full list goes in the speaker notes, but group
first so that does not happen. Keep `notes_for_cover` to 3 short lines.

### 5. Check it

```
python scripts/preview_slides.py "<out>/<pdf name>.pptx" "<out>/preview" --slides 1,2,3,4
```

This draws the slides from the `.pptx` itself into PNGs (headless Chrome). Open
each PNG and check: nothing overlaps, no text runs off, words are big enough to
read on a phone. Fix `deck.json` and rebuild if not.

Then check the facts once more against the PDF: page count, every sheet number
and title, and two or three references picked at random.

### 6. Reply

Short, plain:

- Path to the `.pptx` and the preview PNGs.
- Number of slides, and the sheet list as a small table (sheet, title, page).
- Anything odd in the set (repeated sheet numbers, sheets referenced but not in
  the set, pages you could not read).

## Do not

- Do not fill a gap with a likely title or a typical reference.
- Do not copy wall, door or room tags as references.
- Do not summarize from the title alone: look at the picture.
- Do not change the design of the deck per run. Use the script.

## If a helper script can't run

In the Claude app the sandbox may not have Playwright, Chrome or PyMuPDF. If a script in `scripts/` fails for that reason, do not stop: try `pip install` once, and if that fails, do the same step yourself with what is there (read the PDF with pypdf or pdfplumber, write the file with python-pptx or openpyxl, or read the picture directly). Skip any preview picture that needs a browser. Always deliver the main result, the .pptx, and say in one line which optional step was skipped.
