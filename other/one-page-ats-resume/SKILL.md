---
name: one-page-ats-resume
description: "Create raw LaTeX for a one-page, ATS-friendly resume from a supplied resume or LinkedIn profile PDF. Use for resume source code, not LinkedIn About copy or a profile audit."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# One-Page ATS Resume (LaTeX)

## Inputs

1. A resume or a LinkedIn PDF export, complete text.
2. The target role or a job posting. Preferences for sections, length of bullets and contact details to show.

## Steps

1. Extract contact details, summary, experience, projects, education, skills and certifications. Keep only what is supplied.
2. Choose the content for one page: 3 to 5 bullets for the latest role, fewer for older roles. Bullets start with a verb and end with a result. Use the keywords of the target role where true.
3. Write complete, compilable LaTeX:
   - `\documentclass[10pt]{article}` with `geometry` margins near 0.6 in, no columns, no tables for layout, no images, no icon fonts.
   - Plain section headings in this order: Summary, Experience, Projects, Skills, Education.
   - Escape the special characters `& % $ # _ { }` in the text.
   - Use `hyperref` only for plain links.
4. Check the length: if the content would run past one page, shorten the oldest bullets first and say what was cut.

## Output

Only the raw LaTeX, starting with `\documentclass`, with no Markdown fences and no commentary around it. Put any questions or cut notes before it in a separate short message when needed.

## Rules

Never invent employers, dates, degrees, numbers or skills. Mark a missing fact in a LaTeX comment, not in the visible text. Do not include the user's date of birth or photo unless asked. For LinkedIn About copy use `magnetic-about-section`.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
