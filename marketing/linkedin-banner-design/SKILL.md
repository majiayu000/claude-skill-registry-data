---
name: linkedin-banner-design
description: Designs LinkedIn background banners for any profession, guided or fully automatic, with safe zone layouts, rounds of concepts, an editable banner page, other platform sizes and branded team sets.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Banner Design

A meta skill with 9 prompts. Each prompt produces a different banner deliverable.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 9 in order. Prompts 6 to 9 build on the concepts from earlier outputs.
2. Run one: "Run Prompt 2".

## Inputs

1. Primary headline (what you do, 8 to 10 words max) and secondary tagline.
2. CTA text (3 to 4 words) and the URL or booking link.
3. Social proof: one to three items (metric, certification, award, notable employers or clients the user may legally show).
4. Brand colours (hex), fonts, logo.
5. A realistic photo of the user, if the banner includes one, and any realistic changes wanted (for example, casual shirt to dark suit).
6. Industry, audience and goal.
7. A screenshot of the user's banner area, to locate the profile photo overlap.
8. Optional: 2 or 3 banners the user likes, for mood only.

## Shared rules

1. Final size 1584 x 396 px (4:1). Keep the bottom left area (about the left 25 percent of the lower half) free of text because the profile photo covers it on desktop and phone.
2. One idea per banner. The headline must read at phone size.
3. Realistic photo edits only. No cartoon, painting or illustration filters on the person.
4. No second photo of the user unless asked.
5. Never copy wording, logos or brand assets from reference banners. Use tool or company logos only where the user has the right to show them and it does not imply endorsement.
6. Prefer the user's own words from their profile or website. Mark which lines are theirs and which are new.
7. Flag every claim the user should verify before going public.
8. Never upload or post the banner. The user does that.

---

## Prompt 1: Guided banner (ask first)

Steps:
1. Ask for the inputs above in one message and wait.
2. When the image tool cannot output 4:1, generate 16:9 and place all content inside the middle 30 percent horizontal strip. The top 35 percent and bottom 35 percent hold only background so the user can crop to 1584 x 396.
3. Layout inside the strip: CTA button top left, above shoulder level. Enhanced photo centre left. Headline on the right with the tagline directly below. Social proof as a small clean row bottom right.
4. Background: brand colours with subtle geometric shapes, gradients, lines or depth. Never flat, never so busy that text loses contrast.

### Output 1: Banner image or full image prompt, plus crop instructions

---

## Prompt 2: Automatic banner (no questions)

Steps:
1. Read the profile, resume, achievements and photo the user supplied.
2. Decide positioning, headline, tagline, CTA, the strongest social proof, palette (from photo, existing branding and industry) and style.
3. Apply the Prompt 1 layout and crop method.
4. Explain each decision in one line so the user can change it.

### Output 2: Banner plus a decision log (headline, tagline, CTA, proof, palette, style, reason each)

---

## Prompt 3: Clean value proposition banner (no photo)

Rules: 4:1 ultra wide, modern gradient in the user's palette with subtle depth, bottom left 25 percent quiet, high contrast sans serif headline right or centre right, smaller subline with role or focus areas, minimal abstract visuals that represent the industry, no watermarks.

### Output 3: Image prompt and finished banner if a tool exists

---

## Prompt 4: Three element banner

Elements only: What I do (bold positioning, 8 to 10 words), one social proof signal, one CTA. Ask the user's palette before finalising. Exact 1584 x 396, key text safely centred.

### Output 4: Banner with the three elements labelled

---

## Prompt 5: Profession style starters

Give one tailored banner prompt for each, filled with the user's details where known:
1. Corporate leaders, managers, consultants: dark palette with a premium accent, minimal skyline or architecture, elegant sans serif.
2. Technical and data roles: subtle circuit or network pattern, cool gradient, uncluttered.
3. Creatives and marketers: bold colour splash, abstract strokes, centred tagline.
4. Coaches and founders: aspirational scene, outcome tagline, CTA such as "Book a strategy call".
5. Universal: split layout, geometric shapes left, text area right.
6. Universal: blurred workspace, semi transparent overlay, name, role and core strength.
7. Universal: a day in the work icon row (tools of the trade).
8. Career story strip: a 16:9 image split into 3 equal rows, each row a repeat of one career narrative style, touching with no borders or overlap, built from the user's About and history.

### Output 5: Eight ready prompts

---

## Prompt 6: Concept rounds page

Steps:
1. Build a single web page titled "LinkedIn Banner Rounds".
2. Round 1: 4 clearly different directions.
3. Show each banner inside a copy of the user's profile at desktop and phone width with their photo in place.
4. Give each banner a short code (R1 A, R1 B...).
5. Standing rule: every new version goes in a new round on the page. Never replace or delete earlier rounds.

### Output 6: The rounds page as an HTML file or published page

---

## Prompt 7: Reimagined round from references

Steps:
1. Study the reference banners for mood, type, spacing and layout only.
2. Inputs: the user's direction in one sentence, tools or method in order, what buyers care about, one line with personality.
3. Create 10 concepts that differ in layout, not only colour. Some use the personality line, some show tools or method with a buyer benefit tagline. At least one light and one dark background. Nothing behind the photo.
4. Give each a code and one sentence on the idea. List claims to check.

### Output 7: New round added to the page, with concept notes

---

## Prompt 8: Banner editor page

Build a page titled "LinkedIn Banner Editor" for chosen codes. Per banner:
1. Live preview in a profile copy plus a phone preview.
2. Text boxes for headline and subhead (Enter makes a new line), a size slider for each, a horizontal position slider.
3. A top left box prefilled with the user's URL.
4. A red warning when text runs behind the photo or into another element.
5. Reset button, Download PNG at exactly 1584 x 396 and Download 2x at 3168 x 792.
6. Background switcher with several styles in brand colours, a colour switcher between brand and original colours, show or hide for a small line above the headline.
7. Draw so the download matches the preview, load fonts before drawing, save edits in the browser with safe error handling, and test every control before delivery.

### Output 8: Editor page, plus a short test log

---

## Prompt 9: Other platform sizes and team set

Part A, rebuild the final banner per channel without stretching:
1. LinkedIn company page 1512 x 256, under 3 MB, text clear of the logo bottom left and away from edges.
2. Facebook page 851 x 315, text inside the middle 640 px, clear of the photo bottom left.
3. X header 1500 x 500, text clear of the photo bottom left and away from top and bottom edges.
Add each as an editor panel with its safe area warning and PNG plus 2x downloads. Check each size against the platform's current help page and report changes.

Part B, team set: lock layout, colours, fonts and logo. Only name, title, one line and personal URL change. One editor with a dropdown of people, 1584 x 396 with PNG and 2x downloads and the photo overlap warning.

### Output 9: Channel panels and team editor

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
