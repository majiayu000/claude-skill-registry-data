---
name: paper-illustrator
description: Use when creating or revising publication-ready scientific conceptual figures, system overviews, architecture diagrams, or data-flow illustrations, either as editable LaTeX/TikZ vector figures or as image-generated PNG and PDF artwork. Not for numerical results plots.
---

# Paper Illustrator

Create or revise scientific figures with exactly one method. Select the method, read only its file, and follow it exactly.

## Select the method

- **LaTeX/TikZ (default):** use [methods/latex-tikz.md](methods/latex-tikz.md). Delivers editable TikZ source and a vector PDF.
- **Image generation:** use [methods/image-generation.md](methods/image-generation.md) only when the user explicitly asks for a PNG, generated artwork, or an image-generation model.
- An explicit user choice of method overrides this default.
- In update mode, keep the method that produced the target figure unless the user asks to switch.

## Rules

- Do not combine the two methods or apply rules from the unselected method file. Each method's prohibitions apply only while that method is selected.
- Where a method file refers to "this skill", it means this skill running that method.
- Plain paths such as `references/...` and `assets/...` in method files are relative to this skill's root folder.
- For numerical results plots, use the scientific plotting skill instead.
