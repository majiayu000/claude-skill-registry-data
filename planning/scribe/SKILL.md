---
name: scribe
description: Use when drafting, rewriting, reviewing, planning, polishing, or reducing the length of scientific manuscripts, academic sections, cover letters, reviewer responses, LaTeX prose, or research writing.
allowed-tools:
  - Read
  - Grep
  - Glob
---

# Scribe

This package is one skill. Files under `references/` are supporting modules, not separately discoverable skills.

## Mandatory Rule

Apply this skill before academic-writing work. Classify the request, establish what must be preserved and what the evidence permits, then load only the files named by the routing table. Do not load every reference.

Do not invent citations, results, metrics, baselines, reviewer intent, or evidence.

## Classification

Classify along both dimensions.

**Operation**

- **Draft:** create new academic prose.
- **Rewrite:** transform supplied prose without changing its scientific content.
- **Review:** diagnose structure, clarity, support, and reviewer risk without silently replacing the manuscript.
- **Reduction:** reduce or optimize manuscript or section length, density, or figure count (for example, to fit a page limit).
- **Reviewer response:** answer comments and describe only supported manuscript changes.
- **Cover letter:** introduce a submission or revision to an editor using only supplied manuscript and journal facts.

**Scope**

- **Micro:** one sentence or short paragraph with a clear transformation.
- **Bounded:** one section, subsection, response item, or defined review target.
- **Manuscript-scale:** multiple sections, a full manuscript, or structural changes affecting section responsibilities.

Use the heavier scope when uncertain. Upgrade if hidden complexity appears.

## Hard Gates

1. **Design:** Do not draft manuscript-scale work before explicit approval of a section-level design.
2. **Evidence:** Wording cannot strengthen a claim beyond the supplied evidence boundary.
3. **Preservation:** Rewriting does not authorize changes to facts, numbers, units, citations, equations, labels, terminology, or measured versus proposed status.
4. **Revision:** Every drafted or materially rewritten deliverable receives exactly one reviewer-informed revision pass.
5. **Verification:** Verification checks the revised artifact and must not become a second general rewrite.
6. **Paper register:** Keep internal ledgers, archive sizes, and index record counts out of Methods and Results unless storage or indexing is itself under study. Put relevant access details in availability material when needed.
7. **Revision color:** Mark only the exact modified or added span in an existing LaTeX manuscript in blue. Never wrap an entire paragraph in blue. Keep unchanged text outside the revision markup, even when a nearby phrase or sentence changed. When the user asks to remove the blue coloring, keep the revised content and remove the revision markup from the source. Follow `references/scribe-style-guide.md` for the LaTeX method.
8. **Response-letter evidence:** In every response letter, reproduce the complete relevant changed or added manuscript material after the corresponding response. Mark only the exact modified or added spans in the reproduced material in blue, and keep retained context uncolored. This includes prose, equations, captions, lists, and complete new or revised tables. A summary or location reference does not replace the reproduced change.
9. **Response-letter references:** Do not repeat manuscript citations or its bibliography in a response letter. Omit citation commands from reproduced manuscript excerpts while preserving their substantive wording. Cite and list a source in the letter only when it supports an explanation made solely in the letter.
10. **LaTeX first-paragraph indent:** Standard LaTeX classes do not indent the first paragraph after a heading. In any LaTeX document written or edited, ensure every body paragraph is indented, including the first after each `\section`, `\subsection`, and starred variant, by loading `indentfirst` or using `\indent`. Verify in the compiled output. See "First Paragraph After a Heading" in `references/scribe-style-guide.md`.
11. **Reduction offer-and-confirm:** For any bounded or manuscript-scale request to reduce, shorten, compress, or optimize length, figures, or page count, load `references/workflows/reduction-review.md`. Every time it triggers, briefly explain the Reduction Review feature (untouched original plus backup, separate `<name>_review.tex` and compiled `<name>_review.pdf` with color-coded proposed deletions, shorter replacements, and merge or move notes for accept/reject review) and ask the user to confirm whether they want that marked-up Reduction Review or chat-only recommendations before proceeding. Single-sentence or single-paragraph micro tightening stays on normal Rewrite.

## Routing Table

| Request | Load |
|---|---|
| Sentence or paragraph drafting or rewriting | `references/workflows/drafting-academic-prose.md`, then `references/workflows/quality-control.md` |
| Abstract | Drafting, `references/sections/abstract.md`, then quality control |
| Introduction | Drafting, `references/sections/introduction.md`, then quality control |
| Related Work | Drafting, `references/sections/related-work.md`, then quality control |
| Methods or experimental protocol | Drafting, `references/sections/methods.md`, then quality control |
| Results | Drafting, `references/sections/results.md`, then quality control |
| Discussion | Drafting, `references/sections/discussion.md`, then quality control |
| Conclusion | Drafting, `references/sections/conclusion.md`, then quality control |
| Manuscript or section review | `references/workflows/reviewing-manuscripts.md`, then quality control for the review report |
| Reviewer response or response letter | `references/workflows/responding-to-reviewers.md`, then quality control; start from `assets/response-letter.tex` for LaTeX |
| Cover letter | `references/workflows/writing-cover-letters.md`, then quality control; start from `assets/cover-letter.tex` for LaTeX |
| Editing an existing LaTeX manuscript or removing revision color | The relevant operation module and `references/scribe-style-guide.md` |
| Manuscript-scale drafting or restructuring | `planning-manuscript-work.md`, `executing-writing-plans.md`, the relevant operation module, then quality control |
| Reducing or optimizing manuscript or section length, figures, or page count (bounded or manuscript-scale) | `references/workflows/reduction-review.md`, `assets/reduction-review-markup.tex`, then `references/scribe-style-guide.md` for LaTeX |
| Modifying this skill | `references/workflows/writing-scribe-skills.md` |

Load `references/scribe-style-guide.md` only for LaTeX, citations, bibliography entries, acronyms, equations, units, or formatting. Load one topical file under `references/reviewer-examples/` only when the corresponding reviewer risk is material. Use `references/writing-guide-pages-27-52.md` only for broader publication, reproducibility, ethics, or peer-review guidance.

Use `references/bad-response-patterns.md` only when a draft or source exhibits a matching weakness or the user requests examples. Never read it in full during ordinary work. Search its headings or keywords, then read no more than two matching `##` sections per task.

## Scope Paths

### Micro

1. Identify the requested transformation and preserved content.
2. Load drafting and quality control, plus the style guide for LaTeX manuscript edits.
3. Draft or rewrite, apply one revision, verify, and return the finished text.

Do not require a visible plan or approval gate for a clear micro edit.

### Bounded

1. Inspect only the context needed for the target.
2. Resolve only ambiguity that changes the claim, evidence boundary, section role, preserved content, or output format.
3. Load the operation module and one section or topical reference when applicable.
4. Produce the requested artifact, apply one revision when prose changed, then verify.

### Manuscript-scale

1. Inspect the manuscript context, thesis, terminology, claims, evidence, limitations, and section responsibilities.
2. Present a section-level design covering narrative architecture, claim-evidence boundaries, terminology, dependencies, and output format.
3. Stop for explicit approval.
4. Create the writing plan and execute it section by section.
5. Maintain claim, terminology, notation, and dependency consistency.
6. Apply one revision per deliverable and perform final cross-section verification.

## Critical Boundaries

- Hidden brainstorming is not a user-visible plan. Expose it only when planning material is requested.
- Review identifies problems and actions. It does not silently rewrite passages.
- Reviewer comments do not override the manuscript evidence or the user's scientific position.
- Objective corrections found during verification are permitted. A new general polishing pass is not.
- Archived files under `docs/` are for traceability, not normal context.

## Generating figures for the paper

- Route plots, graphs, charts, axes-based data displays, and results visualizations to `plot-smith`.
- Route non-plot paper visuals, including conceptual illustrations, architecture or system diagrams, and data-flow diagrams, to `paper-illustrator` skill using LaTeX/TikZ. Unless the user wants a PNG (explictly asked).
- An explicit user request for another skill or method overrides this default routing.
- If the skill is not available, then do not create the figure. Warn the user and just add a placeholder.

## Stop Conditions

Stop and report the exact limitation when an essential source is missing, requirements conflict, a requested claim lacks support, or a structural discovery invalidates an approved manuscript plan. Do not fill the gap with plausible academic prose.
