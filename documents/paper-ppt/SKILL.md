---
name: paper-ppt
description: Make an editable PPTX research talk from a paper (LaTeX source or PDF), in Chinese or English, in a plain academic look or a reference deck's look, with the paper's own figures and tables and every panel explained, the talk's logic stated first, one red takeaway per page, step pages and timed speaker notes. Use for 做PPT, 组会汇报, 论文报告, 文献分享.
license: MIT
---

# Paper PPT

A talk deck works when it answers one question in a stated order, every page has
one job and says its point in one short line, the paper's own figures carry the
evidence and every panel shown is explained, and the decoration is gone. The
default look comes from a real lecture deck (Kaiming He's CVPR 2025 tutorial talk):
white pages, a short bold title at the top left, one large figure, a few bullets
with single words in bold, one dark red for short notes and underlines, grey for
asides and sources. Read [references/house-style.md](references/house-style.md)
before designing anything.

## Scope

- **Own paper or survey** with LaTeX source: export figures from the source at full
  resolution (TikZ through the paper's preamble, image figures through pdftoppm) and
  typeset tables from their own `.tex` files.
- **Someone else's paper** with only a PDF: crop figures and tables from the PDF and
  put a source line under each one ("图：作者 et al., 会议 年份, Fig. 3").

Thesis defences and project reports are out of scope for this version.

## Workflow and gates

1. **Read the paper first.** Collect the problem, the contribution, the main figures
   and tables with all their panels, the key numbers, the paper's own section titles
   and questions, and a running example if it has one.
2. **Ask only what the paper cannot tell you**, one question at a time with a
   recommended answer:
   - audience (same field or not) and length in minutes;
   - **languages**: the slide language (titles, bullets, labels), the language of
     the grey line under each title, the language of the red takeaways, and the
     language of the speaker notes. For English slides and an audience that reads
     Chinese faster, recommend Chinese for the grey line and the takeaways;
   - the computer and software used to present (fonts), the default look or a
     reference deck, and whether a handout PDF is wanted.

   See [references/brief-and-outline.md](references/brief-and-outline.md).
3. **Outline in the conversation** (no separate planning file unless asked):
   - **The logic of the talk first**, in three to six lines: the question the talk
     answers, its parts in order, and how each part is told (for example: claim,
     then measurement, then repair attempt). Every page serves this line.
   - **One line per content page**: its job; what the audience knows before it and
     what it adds; the page pattern and the reference page it follows; the figure or
     crop; the on-slide text; the red takeaway in the takeaway language; the steps;
     the minutes. Budget about one content page per minute.
   - **Panel inventory**: every panel of every paper figure or table used on a
     content page, with the page and step where it shows and the sentence of the
     notes that explains it.
   - **Glossary**: each term of the talk in every language the deck uses, fixed
     before writing.

   Copy the logic, the page table and the panel inventory into a comment block at
   the top of `build.js`, so later edits keep them.
4. **Pilot three pages** with real content: the cover, the hardest figure page, and
   one diagram page. Render, check them yourself, get an independent review (step 6),
   fix, then show the user and **wait for approval** before building the rest.
5. **Build the full deck** with the same rules. Fix, or knowingly accept, every
   check the tools print: `deck.js` warnings at build time (a title wider than its
   box, text that overflows, a note longer than two lines, an arrow with no room),
   `pdf_crop.py` warnings (a crop edge or a mark that cuts ink), and the timing from
   `notes_timing.py`. Look at every rendered page at reading size (150 dpi), beyond
   the contact sheets: a note that overlaps other text shows only there. Produce
   side-by-side images with the reference pages when the reference is available.
6. **Independent review** by someone who did not build the pages, in two passes:
   - **Logic and coverage**: page by page, what the audience knows before and what
     the page adds; the panel inventory (every panel shown is explained); each red
     takeaway read alone; terms against the glossary; every number and claim
     against the paper.
   - **Layout**: five criteria scored 1 to 5 (type hierarchy and weight;
     whitespace and density; emphasis as in the reference; alignment and margins;
     figure-to-text ratio), with a concrete fix (page, element, change) for every
     score below 4.

   Use a separate reviewing agent if the environment has one (for example an `agy`
   terminal in Orca), otherwise a fresh subagent or session.
   Give the reviewer a copy of the PDF named by round. Check each factual claim of
   the review against the paper before acting on it. After the fixes, look at every
   changed page yourself; in the next round, ask the reviewer to check that the
   earlier fixes still hold. See [references/review.md](references/review.md).
7. **Deliver one PPTX** in the place the user asked for, with its PDF and, if asked,
   a handout PDF (`handout.py`). Say plainly what was not checked (for example that
   previews use substitute fonts and that no PowerPoint or WPS was available to play
   the file).

## Rules that decide whether it looks right

- **One message per page, said in one red takeaway.** Each content page states its
  point once, in a short red note on the step where the speaker says it: one line,
  two at most, in the takeaway language. It reads alone: a subject, the claim and
  its condition; an arrow between two numbers names the two states. The cover, a
  full-page overview, the roadmap and backup pages need none.
- Short titles: a phrase or a short question on one line. Under the title, one grey
  line: the paper's own section title or question, or the page's question in the
  audience's language.
- **Languages.** Titles, bullets and figure labels are in the slide language. A
  second language appears only in the grey line under the title and in the red
  takeaways. Speaker notes are in the language the speaker will speak. Terms follow
  the glossary on every page; a word defined as a metric names only that metric.
- **Every panel shown is explained.** Each panel of a paper figure on a content page
  gets a step of its own, or a sentence of the notes while the whole figure is on
  screen. A panel the talk does not need is cropped away.
- No cards or tinted boxes around text, no round number badges, no enlarged or
  coloured numbers (a number goes into a sentence or a three-line table), no title
  bars or eyebrow lines, no progress bars, no decorative icons, no page numbers
  unless the user asks.
- Emphasis: bold for one or two key phrases per bullet; dark red only for the
  takeaway and short notes beside the thing they are about, a thin red underline,
  or a thin red ellipse. A red mark never crosses other text or lines: underline by
  default, an ellipse only around something with white space around it, and no
  extra mark on a callout the figure already frames. Parts not yet discussed are
  faded, never hidden behind a white box with a visible edge.
- Red comes last on a page. The speaker first presents the content (figure, table,
  bullets), then turns to the point; each red underline, ellipse, note or question
  appears on the step page for that turn, never on the first view with the content.
  A red note turns black on the next step that adds another one.
- A strong overview figure gets the whole page; the speaker notes say how to walk
  through it, region by region, and the steps fade everything except that region.
- **Whole figure, then the part.** The first time the talk uses one of the paper's
  figures in part, it shows the whole figure for one step (what it covers, in a
  sentence), then the enlarged crop. A later page that returns to another part of
  the same figure may go straight to the crop; its notes name the figure and panel,
  and a small locator (`locator()`) can show where the part sits.
- Fading follows the figure's own structure: veil edges sit in white gaps
  (`pdf_crop.py --gaps`), never through a label, a tick or an arrow. Connectors that
  cross panels are faded whole; when the figure's script can draw them separately,
  export a version without them for the step pages.
- A talk with a recurring structure (a pipeline, a chain, the parts of a method)
  gets a roadmap page right after the overview, and every later page repeats the
  structure as a small pale strip at the top right with the current step boxed.
- Reveals are separate pages with the same content and page meaning, each adding
  to the one before. Do not write animation XML; it cannot be checked here and
  objects can show before their click. Keep reveals few: two or three steps on the
  pages that need them.
- Text on slides and in the notes follows the writing rules in the user's instruction
  files (CLAUDE.md, AGENTS.md or the like; for example, a ban on contrastive framing
  such as "不是……而是……" or "X, not Y": state claims directly, with their
  conditions).
- Speaker notes on every content page: the time for the page (`【用时 m:ss】` or
  `[time m:ss]`), then the words to say, with `（下一步）` or `(next)` where the
  presenter moves to the next step page. Backup pages carry no time mark.

## Tools

All scripts are in `scripts/`. Work in a scratch folder: copy the skill's
`package.json` there and run `npm install` (it pins pptxgenjs 4.0.1 exactly; a bare
`npm install pptxgenjs@4.0.1` records `^4.0.1`). Load the helpers with
`require('<skill>/scripts/deck.js')`; start from `scripts/example_build.js` (Chinese
slides) or `scripts/example_build_en.js` (English slides with Chinese takeaways).
Keep the export of figures and tables in a script in the work folder (for example
`make_assets.py`), so a changed paper figure is re-exported with one command.

| Script | Does |
|---|---|
| `deck.js` | Helper library: pages with steps, text runs (bold, italic, sub- and superscript), bullets, figures, red notes and takeaways (`note`), underlines, ellipses, fading, three-line tables, boxes and arrows of a drawn chain (`node`, `link`), the roadmap and the top-right strip, a locator thumbnail, source lines. `createDeck({ lang: 'zh' or 'en' })` sets sizes and language tags. At save time it prints warnings for titles wider than their box, overflowing text, long notes and arrows without room. |
| `example_build.js`, `example_build_en.js` | One page of each main pattern, Chinese and English; both run in place. |
| `clean.py` | Sets Calibri as the Latin face and DengXian as the East Asian face of every run, removes the repeated paragraph properties pptxgenjs writes (they drop bullets), and checks the structure. Run it on every build. |
| `render.sh` | Builds, cleans, renders to PDF and PNG with LibreOffice (Carlito for Calibri, Noto Sans CJK SC for DengXian), makes contact sheets and prints the timing totals. It replaces only its own outputs in `out/`. |
| `handout.py` | A handout PDF with the last step of each page. |
| `measure_reference.py` | Measures a reference PDF: font sizes in points, colours, title and margin positions, and numbered contact sheets for choosing reference pages. |
| `compare.py` | Side-by-side images of reference pages and your pages for review. |
| `tex_figure.sh` | Compiles one figure file of a LaTeX paper with that paper's preamble; writes the figure as a cropped PDF and a 600 dpi PNG of the same extent. |
| `tex_table.sh` | The same for one table file: set in place, without its caption and citation numbers. |
| `pdf_crop.py` | Works on a paper page or a figure PDF: candidate panel boxes (`--panels`), white gaps for veil and crop edges (`--gaps`), a fraction grid of the page or of a region, as fine as 0.01 (`--grid`), crops that warn when an edge cuts ink (`--box`), and ready `underline()` / `ring()` calls for a phrase, each checked against the ink around it (`--find ... --within`). See [references/figures.md](references/figures.md). |
| `notes_timing.py` | Spoken time of each content page's notes (Chinese at 190 characters, English at 130 words a minute) against the time written on the page; flags long pages, lists backup pages, and gives the pace the written times demand. |

## References

- [house-style.md](references/house-style.md): the default look, measured; the
  language settings for Chinese and English slides; the colour roles.
- [page-patterns.md](references/page-patterns.md): the page patterns and the
  reference pages they come from, with when to use each.
- [reference-mode.md](references/reference-mode.md): how to adopt a reference deck
  the user supplies.
- [brief-and-outline.md](references/brief-and-outline.md): the opening questions,
  the logic, the outline, the panel inventory, timing and notes.
- [figures.md](references/figures.md): getting figures and tables out of LaTeX
  sources and PDFs, crops, marks, fading, source lines.
- [review.md](references/review.md): the two review passes, the rubric and the
  final checks.
- [pitfalls.md](references/pitfalls.md): failures met in practice and their fixes.
