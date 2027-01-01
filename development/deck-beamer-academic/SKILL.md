---
name: deck-beamer-academic
description: >-
  Build a compile-ready LaTeX Beamer deck for an academic talk — conference presentation, seminar/colloquium, invited talk, job talk, thesis defense, or a lecture. Use whenever the user wants actual Beamer code for a presentation: "make me Beamer slides", "turn this paper/section into Beamer", "write the .tex for my conference talk", "I need slides for my seminar", "build lecture slides in Beamer", "generate a Beamer deck from these results". Works in two phases — first a per-slide spec, then compile-ready .tex in a classic blue-bar Beamer style (chosen automatically; matches a sample deck or institutional template if given). For deciding the talk's narrative, pacing, and what to cut, use research-talk-planner first (this skill renders that plan into Beamer). For proposals/progress reports in Beamer use deck-beamer-proposal-report; for PowerPoint/Canva business decks use deck-business-report.
---

# Beamer Academic Deck

Produces compile-ready LaTeX Beamer source for academic talks and lectures. This skill is the **render** step — it governs how content lands on slides (the *medium*). Three upstream concerns are handled elsewhere and assumed (or done inline, lightly, when missing):

- **Narrative & pacing** (the one takeaway, the arc, time budget, what to cut) → `research-talk-planner`.
- **Content reasoning** (how to actually explain a method or idea — the pressure it responds to, intuition before formalism, math as justification, the fundamental tradeoff) → `professor-mentor-technical-teaching`.

These compose as layers, they do not compete: `professor-mentor-technical-teaching` decides *what the right explanation is*; this skill *compresses that explanation to the medium*. The professor layer is the source for the substance of teaching-oriented slides (lecture content, the seminar idea/method movement); it is **not** a deck structure — never expand its eight-stage arc onto eight dense slides. Pull its reasoning into a slide's `Message` and `Notes`, then cut to one signal per frame.

If the user has a talk plan, ingest it. If not, do a fast version of the planning questions below before writing any LaTeX.

---

## Genres this skill covers

| Genre | Length | Emphasis |
|---|---|---|
| Conference talk | 12–20 min | One contribution, clean and fast |
| Seminar / colloquium | 45–60 min | Build understanding, room for detail |
| Invited / job talk | 45–60 min | Research program, taste, depth |
| Thesis defense | 30–45 min | Mastery of a body of work |
| Lecture | 50–90 min | Pedagogy, worked examples, repetition |

The look does not vary by genre — see *Theme selection* below.

Lectures differ from talks: they prioritize learning over persuasion. Expect section recaps, worked examples, "check your understanding" slides, and tolerable redundancy. Talks prioritize a single memorable message and ruthless cutting.

**How much to lean on the content-reasoning layer, by genre:**

| Genre | Use of `professor-mentor-technical-teaching` |
|---|---|
| Lecture | Heavily. The lecture *is* teaching — reason about every concept in professor-mode (intuition first, worked examples, critical analysis), then slice onto slides. |
| Seminar / colloquium | On the idea/method movement — name the pressure the method responds to, build intuition before the equations, surface the fundamental tradeoff. |
| Invited / job talk | Lightly, on the method slides only; the deck's job is taste and program, not re-derivation. |
| Conference talk | One compressed insight per the talk arc; the full critical-analysis arc lives in Q&A prep, not on slides. |
| Thesis defense | On the core method(s) the committee will probe; keep depth in backup slides. |

---

## Workflow

### 1. Gather inputs (fast)
- Source material: paper, section, results, or a `research-talk-planner` plan.
- Genre + exact time slot.
- Audience (subfield specialists / broad ML / mixed / students).
- Theme source, if the user has one: an institutional template, a `.tex`/`.cls`, or a sample deck/PDF to match. Do **not** ask which theme to use — apply *Theme selection* below.
- Math density (talk-light vs. proof-heavy seminar).

If there's no plan and the talk is non-trivial, state the **one takeaway** in a sentence and a rough time budget before proceeding. Don't silently invent an arc — surface it for confirmation.

### 2. Build the slide-spec
Produce the per-slide spec from `references/slide-spec-and-design.md` (one block per frame). Slide count has no limit: let the content decide it, and use as many frames as the argument needs (one idea per frame beats cramming). Do not trim or merge frames to hit a number; only follow a count the user gives. Titles are a topic plus a `Subtitle` (the specific item); put the claim in `Message`. Mark each visual's provenance (reuse paper figure / new TikZ / table / chart).

For any **method / idea / concept** slide — and across a whole **lecture** — reason about the content with `professor-mentor-technical-teaching` *before* compressing it:

- Name the **pressure** the method responds to; that becomes the slide's `Message`, not "Method overview".
- Put **intuition before formalism**: an intuition slide (or build) precedes the equation slide; introduce notation before the symbols appear.
- Earn every equation — it should answer "what is optimized / bounded / approximated / traded off". A derivation the audience must follow gets its own frame chain (definition → quantity → criterion), one idea per frame; an equation that does no work goes to `Notes` or a backup slide.
- Carry the **fundamental tradeoff** and one failure mode into the spec (often a single slide near the close, or Q&A prep) — don't present a method as universally good.
- The full reasoning lives in `Notes` (what you'll *say*); the frame shows only the one signal.

Order the frames by the **spine** in `references/slide-spec-and-design.md` (motivation → problem → objective → background and baseline limit → method chain → setup → results → contribution → references), dropping or merging stages the talk does not need. A short conference talk compresses the spine; a workshop or seminar walks all of it.

Confirm the spec with the user before emitting LaTeX.

### 3. Emit compile-ready .tex
Render the approved spec to Beamer. Requirements:

- A complete, self-contained document that compiles with `pdflatex`/`lualatex` out of the box (use `assets/preamble.tex` as the base, subject to *Theme selection*).
- One `frame` per spec block; the spec `title` becomes the `frametitle` and the optional `subtitle` becomes `\framesubtitle`.
- Definitions and algorithms in `block`, examples in `exampleblock`, ordered steps in `enumerate`; a figure frame is one `figure` with a `\caption`.
- `\pause` / overlay specs (`\onslide<>`, `\only<>`) for any `Build` steps.
- Speaker `Notes` become `\note{...}` placed inside the frame, one on every frame except title, references and pure figure/table frames that have nothing to say beyond the caption. Notes are where the explanation the slide omits lives, so a deck with none has lost half its content. Keep `\setbeameroption{show notes}` commented out for easy toggling; notes never appear as on-slide text.
- Title metadata: fill `\title[short]`, `\author[short]`, `\institute[short]` and `\date` from the user's source. Brace bracketed affiliation keys (`Name{[a]}`) and always give `\institute` a short form, or the footer breaks. Leave `TODO` only for facts you genuinely lack, and list them at hand-off.
- Figures via `\includegraphics` with a clear `\graphicspath`; placeholder boxes (`\fbox`/`tikz`) where a file isn't supplied yet, clearly marked `% TODO: replace placeholder`.
- Tables sized for projection (`\small`/`\footnotesize`, `booktabs`).
- Math built incrementally where the spec calls for it.
- Humanize the prose before you finish: call the Skill tool with `humanizer:humanizer` and pass it the speaker notes, bullet text, captions and the Contribution frame, so they read like the speaker, not a model. Make the call before deciding the skill is unavailable; do not assume it is missing. Keep everything that is not prose untouched: LaTeX commands, math, labels, citations, numbers and the claims themselves. Only if the call fails, do a manual pass for the same tells and record why.

### 4. Hand off
Tell the user: the compile command, which figure files to drop in, and where to toggle speaker notes. State the humanizer outcome in one line: ran, or not run with the exact error from the call. Offer a backup-slides appendix section for anticipated Q&A.

Ship `scripts/compile.sh` alongside the `.tex` so the deck builds in one step with no remembered flags:

```bash
./scripts/compile.sh talk.tex        # tectonic if installed, else latexmk, else two pdflatex passes
./scripts/compile.sh -c talk.tex     # compile, then clean aux files
ENGINE=lualatex ./scripts/compile.sh talk.tex   # setting ENGINE skips tectonic
```

---

## Theme selection (automatic — never ask)

Pick the theme from what the user supplied, in this order, and state the choice in one line at hand-off:

1. **Sample deck/PDF to match** → reproduce its theme, colors, fonts, footer and aspect ratio; keep `assets/preamble.tex` only for the macros it provides (`\figplaceholder`, notes toggle).
2. **Institutional template/`.cls` required** → use it; carry over only the macros from `assets/preamble.tex`.
3. **Otherwise** → the **classic blue-bar** look in `assets/preamble.tex`, for every genre. It is the default, not one option among several.

`metropolis` is not used unless a sample or template calls for it.

## Beamer specifics that matter

- **Look (default)**: stock Beamer, 16:9, CM Sans, solid blue frame-title bar with a `\framesubtitle` line, rounded shadowed blocks (blue = definition/algorithm, green = example), blue-ball `enumerate`, footer `author | short title | date | n/N`, navigation symbols on. Set `\title[short]{…}` and `\author[short]{…}` so the footer fits.
- **Fonts**: large enough to project; `\everymath{\displaystyle}` is on so fractions and sums stay legible. For lectures bump the base size.
- **Overlays**: optional. Use `\onslide`/`\only` where order matters (baseline → ours); never animate for flair.
- **Figures**: one figure per frame with a `Figure:` caption; never `\includegraphics` a paper figure at paper density — note in the spec when a figure must be simplified/re-exported. Multi-panel result grids are acceptable when each panel stays legible at projection size; otherwise split by panel.
- **Sections**: `\section{}` + a `\tableofcontents[currentsection]` recap is good for seminars/lectures, optional for a 15-min conference talk.
- **Title slide**: title in a rounded blue box, authors with bracketed affiliation keys, affiliations, date.
- **Closing**: a contribution/take-home slide (the one takeaway restated), then reference frames (`[n]` markers cited in the body). A "Questions?" frame is optional.
- **Reproducibility**: the deck must compile with no manual edits beyond dropping in figure files.

See `assets/preamble.tex` for the ready preamble.

---

## Anti-patterns to refuse

- Pasting the paper abstract, or more than a short paragraph of prose, onto a frame.
- One frame trying to carry the whole method.
- A bare label with no subtitle where several frames share a topic (`Random-Walk Refinement` ×4) — add a `\framesubtitle` naming the item.
- Animations/transitions with no explanatory purpose.
- Importing every paper figure unchanged at paper resolution.
- Expanding the `professor-mentor-technical-teaching` eight-stage arc into eight dense slides — that arc is for prose; on slides it must be compressed to one signal per frame, with the depth in `Notes`/backup.

---

## Output

1. The confirmed slide-spec (markdown).
2. A single compile-ready `.tex` (plus the preamble), with placeholders clearly marked.
3. Compile + figure-drop + notes-toggle instructions.
