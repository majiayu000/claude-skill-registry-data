---
name: linkedin-carousels-and-post-graphics
description: Plans and builds LinkedIn carousels, hand drawn style infographics, Featured tiles, article covers, event graphics and editable designs for any brand, with outline approval before any image is made.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Carousels and Post Graphics

A meta skill with 6 prompts. Each returns a design brief, image prompts or finished files.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 6 in order.
2. Run one: "Run Prompt 1".
3. For carousels, stop after the outline and wait for approval before making slides.

## Inputs

1. The content: notes, a post, an article, a list of points.
2. Brand style: colours (hex), fonts, logo, tone. If none, propose a palette and wait for a yes.
3. Goal of the graphic and the audience.
4. Any photos or logos the user owns and wants included.

## Shared rules

1. Use the user's exact words when they supply them. Never add claims, numbers or quotes.
2. No signatures, handles or follow lines unless the user asks and supplies their own.
3. High contrast, one focal point per slide, large text that reads on a phone.
4. Use a renderer (HTML, SVG or code) when text accuracy matters. Image generation text must be checked letter by letter.
5. Never post the graphic. The user publishes it.

---

## Prompt 1: Carousel strategy and outline

Steps:
1. Analyse the content and pick one primary takeaway.
2. Propose a slide by slide outline: hook slide, 4 to 8 value slides, summary slide, CTA slide.
3. For each slide: headline (max 8 words), supporting text (max 25 words), visual idea.
4. Define the style: 1080 x 1350 (4:5), palette, type hierarchy (bold display for headlines, clean geometric sans for body).
5. Stop and ask for approval.

### Output 1: Outline table and style card

---

## Prompt 2: Carousel production

After approval:
1. Build every slide at 1080 x 1350 in the same style.
2. Keep margins of at least 80 px and a slide counter.
3. Export as individual PNGs and one PDF document for LinkedIn upload.

### Output 2: Slide files or one image prompt per slide

---

## Prompt 3: Hand drawn whiteboard infographic

Image prompt template:
"A photograph of a real whiteboard or large notebook page with a hand drawn infographic. Everything drawn with coloured marker pens (black, blue, red, green) and highlighters (yellow, orange). Slightly imperfect, wobbly lines with ink texture. No digital fonts: all text hand printed in marker. Portrait 1080 x 1350. Layout: [title at top, sections, arrows, icons, key points]. Large, legible text. Multi colour emphasis."
Fill the layout from the user's content.

### Output 3: Filled image prompt plus a text check list

---

## Prompt 4: Featured tile and article cover

1. Featured image 1200 x 627 px. Ask colours, style and message one at a time if missing. One focal point, high contrast, clean.
2. Article cover 1280 x 720 px with the exact article title.

### Output 4: Both designs or prompts

---

## Prompt 5: Single post, story, poster or event graphic

Size options: 1080 x 1080 square post, 1080 x 1350 portrait, 1080 x 1920 story, A4 or letter poster. Include date, time, place and CTA for events. Use the user's photos and logos only.

### Output 5: Design or prompt per format

---

## Prompt 6: Editable and living design

1. Build the design as separate editable layers (text, shapes, icons, images) in an HTML page or design tool, not a flat image.
2. Let the user change dates, hours or status later without touching the layout.
3. Offer PNG or JPEG export at 1x to 4x.
4. Save each change as a version.

### Output 6: Editable file plus version note

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
