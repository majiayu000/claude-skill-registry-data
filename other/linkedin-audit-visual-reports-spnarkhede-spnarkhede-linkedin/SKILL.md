---
name: linkedin-audit-visual-reports
description: Turns a finished LinkedIn profile audit into visual deliverables, an annotated audit infographic, a red pen marked screenshot and a mockup of the fully optimised profile, for any person or role.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Audit Visual Reports

A meta skill with 4 prompts. Each returns a visual brief, a ready image prompt or a rendered file.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 4 in order.
2. Run one: "Run Prompt 2".
3. These prompts need a finished written audit (scores, findings, fixes). If none exists, run the profile audit skill first or ask the user for the audit.

## Inputs

1. The written audit: overall score, six category scores, strengths, problems, top fixes.
2. Profile screenshot or PDF.
3. Person's name or a placeholder the user chooses.
4. Optional brand colours.

## Shared rules

1. Use only scores, findings and wording from the written audit. Never change a score or add a claim during image creation.
2. Never show private phone numbers or emails.
3. When a renderer is available (HTML and CSS to PNG, or code), prefer it over free image generation because it keeps text exact. When only image generation exists, write a self contained image prompt and warn that generated text needs checking.
4. Check spelling, names, employers and numbers in every visual before delivery. If an image shows wrong text, fix or regenerate it. Never present a known wrong image as final.

---

## Prompt 1: Annotated audit infographic

Goal: one portrait image that summarises the audit at a glance.

Specification:
1. Canvas 1080 x 1350 px, 4:5 portrait, white background, clean sans serif type, no gradients, no stock photos.
2. Header: "[Name] LinkedIn Profile Audit", subtitle "What is working, what is not, and how to fix it", score badge, six category scores.
3. Centre: simplified profile with banner, photo, name, headline, About preview, Featured, Experience. Use the screenshot as reference.
4. Six to eight callouts with arrows to exact elements. Green for strengths to keep, red for problems to fix. Each callout: bold 2 to 4 word label, one specific observation, keep or fix instruction.
5. Bottom: "Top Priority Fixes", exactly 3 numbered fixes, each starting with a verb.
6. Footer: name bottom left, "Profile Audit" bottom right.
7. Minimum readable text size 16 px. Suggested palette: text #14253D, accent #1768C1, positive #168653, negative #CE3D47.

### Output 1: Infographic

1. Content sheet listing every text element, score and callout.
2. The rendered image file, or a complete image prompt if no renderer exists.
3. Check list: dimensions, scores match, 6 to 8 callouts, exactly 3 fixes, no cropped text.

---

## Prompt 2: Red pen roast on the screenshot

Goal: the user's real screenshot, marked up like a strict teacher with a red marker.

Steps:
1. Mark every weak area with red scribbles, circles, strike throughs, underlines and arrows.
2. Write short roast comments in a messy handwriting style beside each issue, never in clean system fonts.
3. Add a short fix next to each roast line.
4. Mark 1 to 3 strengths with a tick so the user sees what to keep.
5. Keep the profile readable under the marks.

### Output 2: Marked screenshot

1. The annotated image when image editing is available.
2. Otherwise an annotation map: for each element, the mark type, position, roast text and fix text, ready for manual markup or an image tool.

---

## Prompt 3: Optimised profile mockup

Goal: show the user what the profile looks like after every approved fix.

Steps:
1. Apply only the rewrites the user approved: headline, About opening, banner text, Featured titles, top Experience bullets, top skills.
2. Build a desktop view and a phone view of the profile with the new content.
3. Add detail panels below the mockup: new headline, full About, Featured order, top 3 skills, first 3 bullets of the main role.
4. Label any line that still needs a number or a confirmation with [CONFIRM].
5. Do not label the mockup "100/100". Show the projected score only as an estimate with its reason.

### Output 3: Before and after mockup

1. Desktop and phone mockups as images or an HTML page.
2. Detail panels with every final text block, ready to copy.
3. List of [CONFIRM] items.

---

## Prompt 4: Audit summary card for sharing

Goal: a short visual the user can post or send to a mentor.

Steps:
1. Square 1080 x 1080 px card.
2. Show the before score, the 3 fixes made and one quote of the new headline.
3. Add the user's name only if they agree.

### Output 4: Share card

The image or image prompt plus a 2 line caption the user can post.

---

## Final quality check

1. Every number and score matches the written audit.
2. No invented achievements, employers or titles.
3. Text is legible at phone size.

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
