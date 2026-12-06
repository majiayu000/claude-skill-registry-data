---
name: venue-templates
description: Format academic manuscripts, LaTeX papers, BibTeX bibliographies, and compliance checklists for target journals and conferences (IEEE, ACM, NeurIPS, ICML, Nature, Springer). Use for LaTeX formatting and paper submission prep.
license: MIT
source: K-Dense-AI/scientific-agent-skills
---

# Academic Venue & LaTeX Formatting Templates

Adapted for ApexCluster from `K-Dense-AI/scientific-agent-skills` (`skills/venue-templates`, MIT).

## Purpose

Prepare clean, compilation-ready LaTeX manuscripts, BibTeX files, and venue-compliance checklists aligned with major scientific conference and journal submission requirements.

## Step 1: Identify Venue Constraints First

Before writing or refactoring LaTeX, lock down the target venue parameters (confirm from user brief or official CFP):

- **Document Class & Column Layout**: Single-column vs. two-column (`IEEEtran`, `acmart`, `llncs`, `article` with venue `.sty` such as NeurIPS/ICML/ICLR/CVPR, or `revtex4-2` / `elsarticle`).
- **Page & Word Limits**: Main body page cap (excluding references/appendices), abstract word ceiling, and figure/table caps.
- **Review Policy**: Double-blind anonymization rules (strip author names, affiliations, grant numbers, repo URLs, and self-identifying citations such as "In our previous work [X]...") vs. single-blind / camera-ready mode.
- **Required Statements**: Ethics/broader impact statement, reproducibility checklist, data/code availability, funding/conflict-of-interest disclosures.

## Step 2: Clean LaTeX Authoring Standards

- **Minimal, Portable Preamble**: Load only standard, widely available TeX Live packages (`amsmath`, `amssymb`, `booktabs`, `graphicx`, `hyperref`, `microtype`, `xcolor`, `algorithm2e` or `algpseudocode`) and respect venue bans on modifying margins (`\vspace` hacks, negative `geometry` overrides, or unauthorized font shrinking).
- **Publication-Quality Tables**: Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) with zero vertical rules, right-aligned numeric columns, bold best results + underline second-best, and self-contained captions above tables.
- **Figures & Math**: Use vector graphics (`.pdf`/`.eps`/TikZ) where possible, clear captions below figures, consistent macros for mathematical symbols (`\newcommand{\R}{\mathbb{R}}`), and explicit `\label{sec:...}`, `\label{tab:...}`, `\label{fig:...}`, `\label{eq:...}` with `\cref` or `Section~\ref{...}`.
- **BibTeX Discipline**: Use stable citation keys (`lastname2025keyword`), protect proper nouns and acronyms in titles with braces (`{Transformer}`, `{LaTeX}`), include complete venue/year/pages/DOI where verified, and never fabricate BibTeX entries.

## Step 3: Submission Compliance Verification

Run through a strict pre-submission checklist before handoff:
- [ ] Double-blind anonymity verified (if required)—no identifying author metadata, acknowledgements, or repository links.
- [ ] Zero undefined citations (`?`), unresolved cross-references (`??`), or overfull `\hbox` spills in compilation logs (when a TeX toolchain is available in the sandbox).
- [ ] Page budget, abstract length, and required venue checklist items explicitly reported to the user.
