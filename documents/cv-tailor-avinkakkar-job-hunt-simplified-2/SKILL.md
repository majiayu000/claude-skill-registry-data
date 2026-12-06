---
name: cv-tailor
description: Builds a one-page, ATS-friendly CV tailored to one job, using only facts from the Professional Bible and the positioning variant chosen in the evaluation. Checks keyword coverage and the user's writing rules, then renders HTML and PDF. Use when the user decides to apply to a role, or asks for "a CV for this job".
license: MIT
---

# CV Tailor: one job, one true, one-page CV

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

Inputs: the evaluation report (variant, keywords), the Bible, `workspace/positioning.md`.
Outputs in `workspace/cvs/`:
- `{NNN}-{slug}.json` the CV content (schema: `templates/cv-payload.example.json`)
- `{NNN}-{slug}.html` and `.pdf`
- `to-send/{Name}_{Position}_{Company}.pdf` the copy to attach (naming from the Bible)

**Read first:** `skills/cv-tailor/references/cv-building-rules.md`, the full CV playbook (structure, absolute rules, format, ATS gate, file naming). Rules in the user's Bible override it.

## Steps

### 1. Gap check first
Before writing, restate in two or three lines any hard mismatch from the report
(title, domain, years). If the user already said to go ahead, do not ask again.

### 2. Assemble the content (JSON)
Start from the positioning variant, then tailor:
- **Headline:** one line, in the posting's language, true to the Bible.
- **Summary:** 3 to 4 sentences. Years of experience, the 2 to 3 proof points that hit
  this job's must-haves, education if it is an asset. Every number from the Bible's
  metrics ledger.
- **Skills:** 4 to 6 category rows, ordered by this job's priorities. Use the posting's
  words where the user really has the skill ("competitor analysis" vs "competitive
  intelligence"). Only skills in the Bible; never anything in "Never claim".
- **Experience:** strictly reverse chronological, one entry per employer, official
  titles. 2 to 5 bullets per role, more for the recent and relevant ones.
  Each bullet: action verb (true to the ownership level), what, scope, result with a
  number. Reorder and rephrase Bible facts; never add new ones.
- **Education, certifications, projects:** as the Bible states them.

### 3. Check against the rules
Run `python scripts/cv/check_cv.py workspace/cvs/{file}.json --bible workspace/professional-bible.md --keywords "kw1, kw2, ..."`
It reports:
- keyword coverage (aim for 80%+ of the report's keywords, only ones the user has)
- banned characters and words from the Bible's writing rules and "Never claim" list
- bullets without a number
- numbers that do not appear anywhere in the Bible (possible fabrication: fix or
  remove each one)

In a chat app, do these checks yourself and list the results.

If a keyword is missing and the user genuinely has that skill per the Bible, work it in
and re-check. If they do not have it, leave it out and mention it as a gap.

### 4. Render
`python scripts/cv/build_cv.py workspace/cvs/{file}.json` writes the HTML, and the PDF
if Playwright or Chrome is available (it tells you which). Otherwise open the HTML in a
browser, Print, Save as PDF, A4 or Letter, margins default, headers and footers off.

**One page, full.** If it spills over, cut the least relevant bullets, not the font
size. If it is visibly short, add the next most relevant true bullets.

### 5. Show and save
Show the user: headline, summary, keyword coverage, any gaps, and the file paths.
Copy the PDF to `to-send/` with the naming rule. Update the tracker row (`cv` column).

## Template rules (why the CV looks plain)
Single column, standard section headings ("Professional Experience", "Education",
"Skills"), no tables, text boxes, icons, photos, skill bars, or columns. Real text, not
images. Dates in one consistent format. ATS parsers read this reliably; designed
templates often scramble.

## Chat-app path
Produce the JSON in the chat, then a clean Markdown CV from it. The user can paste the
JSON into `build_cv.py` later, or paste the Markdown into a document editor with a
plain template.

---
*Credit: the plain ATS-first template and the post-build keyword check follow career-ops (`modes/pdf.md`, `verify-ats.mjs`), MIT License. See CREDITS.md.*
