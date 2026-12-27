---
name: cas-exam-converter
description: Convert a CAS "Sample Answers and Examiner's Report" PDF (Exam 5/6/7/8/9, etc.) into per-question markdown files for the questions/<exam-id>/ bank used by the quiz app. Use when the user provides a CAS exam PDF (question booklet + examiner's report, combined or separate) and asks to add, convert, or import exam questions into the wiki.
---

# CAS Examiner's Report → Question Bank Converter

The conversion is a **scripted pipeline**, not a transcription job. Read
`docs/pdf-question-pipeline.md` once for the design; this file is the operating
procedure. `questions/exam-5/cas5-2018f-001.md` is the format reference.

**Do not read the report and type out question files.** The examiner's report
is structured text — `TOTAL POINT VALUE`, `Part a: 0.5 point`, `Sample 1`,
`EXAMINER'S REPORT`, `Part a` — and `pdf_extract.py` parses all of it: point
values, per-part sample answers, per-part commentary, and the booklet's
lettered sub-prompts. Retyping it is the expensive mistake this pipeline exists
to remove.

## 0. Set up

```bash
pip install pymupdf
tesseract --version    # optional; if present, pass --ocr below
```

## 1. Extract

```bash
python3 scripts/pdf_extract.py --exam 5 --year 2019 --session Spring \
    --pdf exam5-spring-2019.pdf --out /tmp/exam-5 --ocr
cat /tmp/exam-5/report.md
```

- `--pdf` for a combined booklet + report (the split is found by the
  `SAMPLE ANSWERS AND EXAMINER'S REPORT` header); `--questions` / `--solutions`
  when they arrive as two files. A paper listed in `scripts/question_sources.json`
  is given by its id instead, `--source cas-6u-fall-2019-paper`: the file is
  fetched into the shared cache and held to the sha256 recorded there.
- `--year` is the **sitting year**, not a data year inside a question: a Spring
  2019 paper about CY 2018 losses is `2019`.
- `--session` disambiguates the two sittings a year, giving ids
  `cas5-2019s-q1` / `cas5-2019f-q1`. Check `ls questions/exam-<N>/` for what
  the same year already uses and match it; ask the user if it is ambiguous.
  An exam sat once a year (Exam 7 in the spring, Exam 8 in the fall) takes
  `--session Spring --single-sitting` (`Fall` for Exam 8): the session is
  recorded and the id stays `cas7-2018-q1`. Exam 6C (`--exam 6c`) is sat
  twice a year, so it keeps the letter — `cas6c-2019s-q1` — including Fall
  2013, the only 2013 paper released (`cas6c-2013f-q1`).
- **Check the paper is the sitting you asked for.** casact.org's Past Exams
  page links "Fall 2016 Exam 6-Canada" to the Spring 2016 paper; the report
  pages' own header says which sitting a PDF is.
- A text layer can be worse than none: Exam 6C Fall 2014's report extracts as
  `Candidatesshouldnotethat…`, every word gap lost. Rasterise that PDF (each
  page drawn as an image into a new PDF) and run it with `--ocr`, then check
  every sample and commentary against the rendered report pages.
- `--ocr` reads scanned booklet pages locally instead of leaving them for
  vision. Always pass it when tesseract is there: on Fall 2016 it recovered 22
  of 26 prompts for nothing. The booklet's question numbers do not survive a
  scan, so the prompts are aligned to the report on their printed point values
  (`align_booklet` — see the design doc); a question that cannot be placed is
  left for vision rather than guessed at.
- **An OCR'd exhibit is never publishable as-is.** OCR reads prose well and
  tables badly — on Fall 2016 it dropped a column of policy counts and turned
  "earned" into "eared". `report.md` names every question whose prompt carries
  an exhibit and renders its pages; check every figure against the image and
  re-transcribe the exhibit into `/tmp/prompts/<id>.md`.
- **A header that spans several columns is joined into each column's name**
  (`Premiums Earned, 1 Direct and Assumed`), never set as a loose line above
  the table: a loose line leaves no way to tell which columns it covers
  (Exam 6U Fall 2018 Q12 and Q14).
- A part whose samples open on *"Bolded sample answers indicate unique subject
  responses…"* is read again from the page's fonts and indents
  (`emphasise_unique_responses`): each unique response bold, its variations
  italic and nested under it. Nothing to do by hand; stderr names a part it
  could not rebuild with the same words.

**Read `report.md`, starting with `Booklet coverage`.** That section is the
one check worth doing before any other, because it is the one thing the rest
of the run cannot tell you: a split in the wrong place still produces a full
set of questions with point values, sample answers and commentary, and no
question text at all. It names where the PDF was cut and how many prompts each
route placed; a banner appears when the booklet half yielded nothing. If
prompts placed is `0 of N`, stop and fix the parse — do not start
transcribing 25 prompts by hand.

Then read the rest: the questions needing vision, the OCR'd ones, the
explanations flagged as unreadable, and any remaining point-sum warning.

## 2. Classify

```bash
python3 scripts/question_classify.py --records /tmp/exam-5/records.jsonl \
    --out /tmp/exam-5/judgments.jsonl
```

`learning_objective`, `difficulty` and `wiki_link` come out settled — on Exam 5
the objective vote measures 96% accurate, since the syllabus has only two. The
**topic** is the real judgment, and it is asked in `review.md` beside the
judgments file: one line per question with the id, its imperative clause, and
five candidates.

**Read `review.md`, not the questions.** For each line set `topic` in
`judgments.jsonl` to the most specific existing `Concepts/*.md` page for the
question's core technique (`Exposure Base`, `Bornhuetter-Ferguson Method`,
`Trended On-Level Premium`). Exact filename, no `.md`. Never invent one; raise
it with the user instead (`CLAUDE.md`).

Two things to know:

- **Ignore the `LEARNING OBJECTIVE(S): A3` codes** the report prints — CAS
  renumbers them between syllabus years. They stay in the record for reference
  and are never written to frontmatter.
- `difficulty` comes from point value and part count; override it if the report
  says the question was a major differentiator.

## 3. Pilot, then write

Two or three questions first, for the user to check — `topic` and
`learning_objective` choices set precedent for the rest of the paper.

```bash
python3 scripts/question_write.py --records /tmp/exam-5/records.jsonl \
    --judgments /tmp/exam-5/judgments.jsonl --only 1-3 --dry-run
```

Each part becomes `## Part a (0.5 points)` with the booklet's sub-prompt, an
`### Explanation` from the clearest sample answer, and `### Examiner Report`
from that part's commentary. Then drop `--dry-run`, and after the user's review
drop `--only`. The writer refuses a question whose topic is still unreviewed —
`--accept-unreviewed` is for a deliberate fast pass with a review to follow,
not a way past a question you have not looked at.

The report's *overall* commentary stays in `records.jsonl`: every
`### Examiner Report` in the bank's format is per-part, and this pipeline does
not invent a section the app does not render.

## 4. Fill the gaps the scripts name

Both override directories live **outside** `/tmp/exam-5`. That directory is the
build: stage 1 rewrites it and clearing it is how you re-extract. A transcribed
exhibit and a rewritten solution are the only things in the run that cannot be
recovered from the PDF, so they never sit inside it.

- **`needs_vision`** — the booklet page is a scan and OCR was unavailable. Its
  page is rendered to `/tmp/exam-5/pages/`. Read the image and write the prompt
  markdown to `/tmp/prompts/<id>.md`, then pass `--prompts`. Transcribe
  exactly: wording, all parts and their point values, every exhibit row as a
  markdown table, bullet assumptions before the lettered parts. Skip page
  furniture.
- **Every exhibit on a scanned paper**, whether or not the question is marked
  `needs_vision`. OCR reads a scan's prose well and its tables badly, and a
  wrong figure in an exhibit is worse than a missing prompt, so on a scanned
  booklet plan to transcribe *all* of them from `pages/` — that is the real
  cost of the conversion and where the time goes. Pass `--render-all` so every
  booklet page is there to read, rather than only the ones the extractor
  flagged.
- **A sample answer that does not read as a walkthrough** — CAS samples are
  candidate handwriting transcribed, so this is common. `report.md` lists the
  ones whose structure the PDF destroyed under **Explanations worth
  rewriting**; work that list rather than reading all of them, and ship
  everything it does not name unchanged. Rewrite into prose plus `$$…$$` /
  `$…$` and save to `/tmp/expl/<id>.md` (one `## Part a` heading per part for a
  multi-part question), then pass `--explanations`. Every figure in a rewrite
  is the publisher's own — a rewrite reorganises, it never recomputes. If a
  second sample shows a genuinely different valid approach, the writer already
  appends it as `Alternatively:`; an override replaces it, so carry the
  report's other samples over yourself — the writer keeps two at most, and a
  dropped sample can be the one that is right (Exam 6U Fall 2019 Q12's Sample 1
  subtracts 132 where the table says 133; its Sample 2 closes). Where samples
  disagree, follow one whose arithmetic closes. **Add no words**: no lead-in
  ("Sample answers include…"), no connective ("where", "so") — the line check
  below lists any word the report does not print.
- **A descriptive part with no numeric answer** — no `### Answer` section;
  synthesise a model answer from what the commentary says was expected.
- **An `### Answer` value** — add it to the part in `records.jsonl` if the
  sample states a single final figure worth surfacing. Never compute one the
  report does not give.

## Writing for readers

What a paper and its examiner's report print is transcribed as printed and is outside `docs/writing-style.md`: never "improve" it. Any text this skill writes itself (a note, a heading, an added explanation) follows that page: plain, said once, no tells (an em dash hinging the sentence, a rule of three, a closing aphorism, exclamation marks).

## 5. Check

```bash
python3 scripts/question_linebreaks.py --split questions/exam-5/cas5-2019s-*   # lines shown as one paragraph
python3 scripts/question_linebreaks.py questions/exam-5/cas5-2019s-* \
    --records /tmp/exam-5/records.jsonl                # read each candidate on the page
python3 scripts/question_lint.py questions/exam-5      # --fix for mechanical ones
python3 scripts/validate_content.py
python3 scripts/verify_check.py --sync
```

`question_linebreaks.py` finds what the Exam 6U fact checks found left after
conversion: a hyphen lost at a report line's end (`direct-toconsumer`), two
lines of working on one, a blank line that splits a list the report runs on,
and words a hand rebuild added. Each is a candidate, not a verdict; fix the
ones the report page confirms.

The linter covers the old per-file checklist: point sums, part sequence, LaTeX
readability, OCR characters. `verification:` is never hand-written
(`docs/verification.md`).

**Then have it fact checked before converting the next paper or set**: a different agent
(`validate`), on this one's packet (`docs/verification-plan.md` §5). Finish every edit first, since
one made after the check is checked again.

## 6. Commit

```
Add CAS Exam 5 Spring 2019 questions 1-12
```

## MAS-I / MAS-II papers

The MAS exams are multiple choice: one scanned PDF of instructions, a booklet
set a question to a page, and an answer key — no sample answers, no report.
The same scripts handle them (design: **Multiple-choice sittings** in
`docs/pdf-question-pipeline.md`); what changes is where the work is.

```bash
python3 scripts/pdf_extract.py --exam mas-i --year 2019 --session Spring \
    --pdf spmasi-19.pdf --out /tmp/masi --ocr --render-all
```

- `Booklet coverage` should say every prompt was placed **by page order,
  checked against the key's count**. If it does not, stop: a shifted page
  would file every prompt under its neighbour's answer.
- **Every prompt is transcribed from `pages/`** into `prompts/<id>.md`, options
  included as `- A) …` lines — OCR drops whole lines and every formula on these
  scans. Graphs are cropped into `Media/Attachments/<id>-<slug>.png` and
  embedded by their raw GitHub URL with alt text a reader could reason from.
- **Every explanation is written** into `expl/<id>.md`, worked to the key's
  letter. One that will not reach the key is a finding for the user, never a
  working bent to fit. A two-letter key (`B & E`) answers the first letter
  and ends on a note that the key accepted both.
- **Settle** topic, objective, difficulty and `bank` as JSON lines with
  `question_classify.py --out judgments.jsonl --settle decisions.jsonl`. A
  MAS-I question on time series, or on the statistical learning the 2026
  MAS-II outline holds (KNN, trees and ensembles, unsupervised PCA, clustering
  — ISLR §2.2, Ch 8, 10, 12), is filed under `exam-mas-ii` with
  `originally_exam: "Exam MAS-I"`. Regression, GLM mechanics and ISLR Ch 5–7
  (cross-validation, bootstrap, subset selection, ridge/lasso, PCR/PLS,
  splines, GAMs) stay in MAS-I. MAS-II questions never move.
- MAS-II Q1–2 read a case study the CAS published separately
  (`casact.org/sites/default/files/2021-03/mas-ii-case-study-f2018.pdf`,
  `…-f2019.pdf`); reproduce the output the statements need, as
  `questions/exam-mas-ii/masii-2019s-001.md` does.

## Known gaps

- `scripts/standardize_questions.py` and `scripts/update_wiki_links.py` have no
  Exam 5+ entries in `ontology_map.py` — do not run them on these banks.
- Exams 6C, 7, 8 and 9 have banks (the 2013–2019 Exam 6-Canada papers, the
  2012–2019 Exam 7 and Exam 8 papers and the 2013–2019 Exam 9 papers) and are
  beta in `examStatus.ts`. Exam 6U's bank, `exam-6u`, is wired through and holds
  the Spring 2017 pilot (`--exam 6u`, ids `cas6u-2017s-q1`); the exam stays *in
  development* until its status moves (`IN_DEVELOPMENT_VARIANTS`, and its row in
  `scripts/exam_catalog.json`). Its other thirteen booklets are scans: `--ocr
  --render-all`, and Fall 2012 / Fall 2013 print their reports in an older layout
  (`docs/question-sources.md`, Step 1).
- An old paper can test material the syllabus has since moved or dropped. Set
  it per question in `judgments.jsonl`: `"bank": "exam-9"` writes it into the
  exam that now covers it, with `originally_exam:` naming its paper; and
  `"off_syllabus": true` keeps a question no current exam covers in its paper's
  bank, for the record, out of quiz draws (`docs/pdf-question-pipeline.md`,
  Stage 3). Its `learning_objective` is then the old syllabus's. Both are
  fields `question_classify.py --settle` applies from a decisions file.
  Decide it by the **reading** the question tests, against the exam page's
  Source Material: the 2013–2019 Exam 9 papers stayed on syllabus only where
  they test Panning, Coval/Jurek/Stafford or one of the two Cummins papers, and
  a question mixing readings goes by where most of its points sit.
- Every `$` in a transcription or rewrite that is money is `\$` — the extractor
  escapes the text layer's, but it cannot tell yours from math.
- The classifier leans on `Concepts/` coverage, which is thinner for Exam 5+
  than for P/FM, so expect a longer review list. Every concept page added
  shrinks it for the next paper.
