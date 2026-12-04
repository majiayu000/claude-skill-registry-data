---
name: paper-schematics
description: "Draw or revise paper schematics in TikZ: page-1 teasers, method overviews, motivation and module figures. Builds a per-paper visual vocabulary, derives the figure from the paper's claim and facts, audits print size, gets independent review, and fits figure and caption into the paper."
license: MIT
---

# Paper Schematics: teaser, method overview, motivation and module figures

The author's taste in one line: **tidy, repeated, dense; little text; let the picture speak**
(整齐 + 重复 + 密集，减少文字，用图说话). A figure earns that look through a fixed visual
vocabulary per paper, glyphs in place of labelled boxes, numbers only where they carry the
claim, and type that stays readable at print size. Every figure's structure starts from what
this paper needs the reader to believe; the exemplars show the look, and their layouts are
instances.

The author does not review plans. Work through to a finished figure, then deliver it with the
evidence listed in Stage 7.

## Scope

- Core: the **teaser** (Figure 1) and the **method overview** figure.
- Same rules, short extra guidance: **motivation** figures and **module-detail** figures
  ([rhetoric.md](references/rhetoric.md) Sections 4 and 6).
- Small data panels inside these figures (a curve in a teaser panel; one or two real inputs
  shown as a failure case or showcase inside a schematic) belong here, because they share the
  vocabulary.
- Out of scope: standalone statistical plots and qualitative result grids (several inputs by
  several methods, in the experiments); the project's plotting tools own them. Body text of
  the paper is out of scope too.
- Routing: `$paper-visual-craft` owns plots and tables; `$paper-framework-figure-studio-pro`
  writes a planning brief without drawing. This skill draws, audits and places TikZ schematics.

## Hard rules (every figure, every version)

1. **Semantic colour.** Each colour stands for one role (an agent, the method, a baseline's
   cost). The same thing has the same colour in every figure of the paper. No decorative colour.
2. **One glyph vocabulary.** The same kind of thing is always drawn with the same glyph
   (e.g. a square for one instance or token). Teaser and overview share the vocabulary.
   Anything a glyph can show is shown by the glyph, and a labelled box is the fallback.
3. **Line types carry meaning.** Each line type (solid, dashed, dotted, thick) means one thing
   in the schematic parts; plot panels declare their series styles (e.g. a dashed variant
   curve). All of them are declared in the vocabulary file; nothing is dashed or dotted for
   decoration.
4. **Little text, dense and aligned.** Numbers only where they carry the claim. No large empty
   areas. Elements align on shared rows and columns and repeat their arrangement.
5. **Type floor at print size.** Design at the final print width and include at 100%. Printed
   text >= 6.4 pt, sub/superscripts >= 4.6 pt, no `\tiny`. The audit checks this at the width
   given to it.
6. **Faithful to the paper.** Before drawing, list the facts the figure must match. Every
   element matches a fact; nothing shows a mechanism the authors have not stated or a result
   that was not measured.
7. **Mechanical audit every version.** Run `scripts/build_fig.sh`, read its findings and look
   at every 600-dpi tile, beyond the overview.
8. **Independent review.** A fresh-context reviewer that did not draw the figure reviews it
   before delivery: another agent CLI or a newly started subagent, whichever is available. A fork of the drawing agent inherits its context and does not count. Follow the
   project's rule on what may leave the machine when choosing one.

**Precedence.** The author's rules in `taste-log.md` and these hard rules outrank a reviewer's
request. Decline a request that would break one, and say so in the delivery report.

Defaults (change them per paper only for a reason) are in
[visual-system.md](references/visual-system.md) Section 2: Helvetica 0.92, 9/8/7 pt nominal,
a tinted panel per agent or data source, the key outside the panels, numbered step badges.

## Files

Paths starting with `<skill>/` are in this skill's directory; all other paths are in the
paper's repository.

| File | Read when |
|---|---|
| `<skill>/taste-log.md` | Always, first. The author's own corrections and the rules derived from them. |
| [references/rhetoric.md](references/rhetoric.md) | Deciding what a figure says and which devices show it. |
| [references/visual-system.md](references/visual-system.md) | Building the vocabulary file; numeric defaults; layout craft. |
| [references/review.md](references/review.md) | Auditing, reading tiles, briefing the reviewer, stop rules. |
| [references/integration.md](references/integration.md) | Placing the figure, the caption, the page check. |
| `<skill>/vocab-template.tex` | Starting a new paper's vocabulary file. |
| `<skill>/exemplars/<paper>/` | Created by the learning loop (none ship with the skill). Look at `*_preview.png` first; read a source only for a specific technique. Each folder has NOTES.md (claim, devices, critique history). To build one, copy the folder to a scratch directory first. |
| `<skill>/scripts/build_fig.sh` | Every build: compile, audit, tiles, preview (`--help`). |

## Workflow

Match the stages to the request. A new figure runs all stages. A local fix (one label, one
arrow, a colour) runs Stages 4-7 on the changed area. A revision of an existing figure starts
with a backup of the current source and PDF and a written critique of the current version
(review.md, Section 3).

**Stage 0 - Set up.** Find the paper source and the figure folder (default
`paper/figures/src/` for sources, `paper/figures/` for the PDFs the paper includes). Find the
venue's `\textwidth` and `\columnwidth` (integration.md, Section 1). Choose a scratch folder for
the 600-dpi tiles (`--audit-dir`). Read `<skill>/taste-log.md`. Open the paper's vocabulary
file `paper/figures/src/vocab.tex`; if there is none, create it from the template
(visual-system.md, Section 1) before any figure. Glance at the exemplar previews, if any exist.

**Stage 1 - Facts.** List the facts this figure must match, numbered F1, F2, ... with their
source: the paper draft (section), the author's notes or messages, the code, or experiment
logs. Include names, symbols and equation numbers the figure will use, and every number it will
print with its source. A result that is not measured yet is drawn as a marked placeholder and
listed as pending in the delivery report. If a fact the figure needs is missing, draw only what
is stated and report the gap.

**Stage 2 - Claim and devices.** Write the one sentence the reader should believe after this
figure. Choose the devices that make it visible (rhetoric.md). Put a contract comment at the
top of the figure's `.tex` (the exemplars show the format): claim, devices and why, the hero
element (what the eye should hit first), what each panel or zone contributes, and the deletion
test (what could be removed without weakening the claim; remove it). Panel count,
quantification and result panels follow from the claim; none is required.

**Stage 3 - Layout.** For a new figure, sketch two genuinely different layouts as rough
compiled drafts (blocks and glyph placeholders, real proportions). Ask the reviewer to pick
one with reasons, against the claim and the deletion test. Then fix the layout constants
(rows, columns, panel edges) as named `\def`s at the top of the file.

**Stage 4 - Draw.** Use only the vocabulary file's colours, glyphs and styles; add a missing
glyph or style to the vocabulary file. Build after each round of changes:
`<skill>/scripts/build_fig.sh paper/figures/src/<name>.tex --width-cm <print width> --audit-dir <scratch>`.
Fix one class of defect per round. If the same defect survives two rounds, change the layout
around it. Before review, run two self-checks and fix what they find:
- **Words:** list every text label in the figure. Each one either names a method unit or
  symbol the text uses, or prints a number that carries the claim; for any other, name the
  glyph that replaces it, or delete it.
- **Space:** list every blank region larger than a module box, and move an element into it
  or reduce the canvas height.

Draft the caption when the figure is stable.

**Stage 5 - Review, passes 1 and 2.** Brief the independent reviewer with the tiles, the
preview, the facts list, the claim and the draft caption (review.md, Section 4). Pass 1: layout
and reading order. Pass 2: accuracy against the facts. At most three rounds per pass; after
that, deliver with the open items listed.

**Stage 6 - Integrate, then pass 3.** Finish the caption, include the figure at 100% of its
print width, compile the paper and check the page count (integration.md). Then review pass 3:
the figure on the rendered paper page at print size. If the figure or caption pushes the paper
over its limit, first shorten the caption or reduce the figure height. If only body-text
changes would make it fit, or the body does not yet cite the figure, stop there and hand the
proposed text to the author or the writing workflow; never edit body text.

**Stage 7 - Deliver.** Report, in the author's language and following the author's writing
rules:
- the one-sentence claim and the devices chosen;
- the figure (preview path, PDF path) and, for a revision, a before/after image;
- the audit result, with every remaining finding explained;
- the reviewer, its verdict per pass, what changed because of it, and any request declined;
- the caption, the page check, and anything pending (placeholders, missing facts, text cuts);
- last, a one-line reminder that another review round is available and what it would target
  (e.g. remaining labels, empty areas, open reviewer items). The author decides whether to run
  it; do not start it unasked.

## Learning loop

- When the author corrects a figure, append an entry to `<skill>/taste-log.md` at once: the
  author's words verbatim, the date, the figure, and the rule derived from it. Apply it to the
  current figure.
- When the author explicitly praises a figure, add it to `<skill>/exemplars/<paper>/`
  (sources, vocab, images it needs, preview, NOTES.md with claim, devices and what made it
  work). Only on explicit praise.
- Lessons that came from a reviewer or from your own work go to the "Worked here" list in
  `<skill>/taste-log.md`, kept apart from the author's rules.
