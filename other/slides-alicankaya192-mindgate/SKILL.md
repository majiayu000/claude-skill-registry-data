---
name: slides
description: Load when the user asks for a presentation, slides or a talk deck, wants to turn an existing PowerPoint (PPTX) file into a web presentation, or wants to improve an existing HTML presentation. On requests such as "make a presentation", "make slides", "pitch deck", "lecture slides", "slides for my conference talk", "turn this pptx into a web page", "presentation". Loaded by the main chat. Not for video (that is style), not for a single-screen interface design (that is expert-design).
---

Workflow skill (not an agent). Related rules: #14, #19, #22, #23, #24, #32, #35, #44, #46. For visual direction and critique load `expert-design` alongside, for code `clean-code`, for text `expert-writing` and `expert-language`.

Output: a single HTML file with no dependencies; CSS and JS inline; it opens in the browser with a double click.

## Fixed rules
1. **A fixed 16:9 stage.** Every slide is written at a design size of 1920×1080; the stage is scaled to the window as a whole, with bands at the edges if needed. Content is not reflowed for phones; there are no breakpoints. Skeleton: `references/stage-skeleton.md`.
2. **No scrolling and no overflow.** If content does not fit, it is not shrunk; it is split onto a new slide.
3. **Slide transitions** use `visibility`, `opacity` and `pointer-events`, not `display: none` (layout classes that come later override it).
4. **A `prefers-reduced-motion` counterpart** is mandatory. A CSS function is not written with a bare minus sign (`-clamp()` is silently ignored); write `calc(-1 * clamp(...))`.
5. **No internal working text on a slide:** process or request notes such as "preview", "template", "option A", a file name, a path, "bold option", "audience: …" are not written on slides. If a header line is needed, use what is real: the deck title, the section, the date, the page number.
6. **No invention.** Figures, quotes, logos and brands are not made up; use content the user gave or content whose source is shown (#24).

## Flow
### 0. Mode
- **New presentation** → step 1.
- **Converting from PPTX** → step 5, then step 2.
- **Improving an existing HTML file:** read it first. Before adding content, count the elements on the slide; if the addition would pass the limit, split it onto a new slide and tell the user. To add an image, make room first. After every change, do the verification in step 4.

### 1. Discovery (all questions in one message)
With the question tool if there is one, otherwise in a single numbered message:
1. **Purpose:** pitch or investor deck, lecture, conference talk, internal presentation.
2. **Length:** short (5–10), medium (10–20), long (20+).
3. **Content:** ready, rough notes, only a topic.
4. **Density:**
   - *Speaker-supported:* one idea per slide, large type, 1–3 points, more slides if needed.
   - *Reading deck:* slides that make sense on their own, grids, tables, annotated drawings; 4–8 points or 4–6 cards.
   - For a mixed need pick the closer one: live persuasion is speaker-supported, a deck to be handed out later is a reading deck.
5. **Typeface:** a web font loaded by link (Google Fonts, Fontshare) makes the presentation fail to open properly offline and sends a request to that site on opening; an embedded font file works offline but makes the file bigger. The user chooses.
If there is content, ask for it. If an image folder was given, look at every image: what it shows, whether it will be used (and why), its dominant colors. Build the slide plan together with the text and the images ("three screenshots → three feature slides") and get the plan approved.

### 2. Style: show, do not ask
- The user is not offered abstract options; **3 style previews that are really different from each other** are made. Each one is the real first slide of the deck: type, color, motion and the overall mood are visible.
- The direction is found with step 4 of `expert-design`: ideas from three separate territories and their anchors. One preview is restrained and safe, one is bold, one is free and specific to the topic. For a serious presentation that carries risk, all three are more restrained.
- If the user named a mood or a style, one preview follows it.
- The previews live in the project folder under `slides-preview/` (`style-a.html`, `style-b.html`, `style-c.html`); open them in the browser, then ask: A, B, C or a mix (which elements).
- If a logo was given, it is used in every preview: the user sees their brand in three forms.
- The `expert-design` AI-trace list applies: the generic typeface, the purple gradient on white, everyone's card.

### 3. Build
- The typeface, palette, ornament language, spacing rhythm and component language of the chosen preview are spread over the whole deck. Missing slide layouts (section, content, quote, comparison, closing) are derived from the same system; no switch to another style.
- The density choice is applied to every slide; a reading slide that turns crowded is split or turned into a more open structure.
- Motion: `expert-design` `references/motion-interaction.md`. One well-built opening is better than effects sprinkled everywhere.
- Navigation: arrow keys, space, swipe on touch; a page number. Speaker notes, if any, as an HTML comment or a hidden `<aside>`.
- If there are no images, images made with CSS (gradients, shapes, patterns) are a complete path.

### 4. Verify (never skipped)
- Open the presentation in a headless browser and take an image of **every slide**: at 1280×720 and at a phone width (e.g. 390×844). On Windows, start the browser from PowerShell; started from Bash it can close without output.
- Look at the images: is the stage 16:9, does text overflow its card, do panels overlap, has internal text from rule 5 leaked onto a slide? A `scrollHeight` check alone is not enough: grid panels can overlap visually.
- Open it once more with `prefers-reduced-motion` on.
- Fix what you find, draw again; deliver when no new finding is left.

### 5. Converting from PPTX
- The content is extracted with `python-pptx`. If it is not installed, stop: write why it is needed and ask for permission to install it (#19, #35); the version is pinned.
- The extracted slide titles, a content summary and the number of images are shown to the user and approved; then step 2.
- All text, images, slide order and speaker notes are kept.

### 6. Delivery
- Give the file path, the style name, the number of slides, the navigation keys; say that colors change from the `:root` variables and the typeface from a single place.
- **PDF** if asked: the print output of headless Edge or Chrome (`--print-to-pdf`), one slide per page; check the page count and the image of a page or two.
- **No publishing:** uploading the presentation to a site or sharing it by link happens only on the user's word (#46); ask which site and whose account.
- **No deletion:** the preview files are left in place; if the user wants them cleaned up, write which files would go and wait for approval (#22).

## Verify before finishing
- [ ] A single HTML file, a 16:9 stage, no overflow or overlap on any slide (checked by image).
- [ ] No internal working text and no invented information on slides.
- [ ] It works with reduced motion on as well; it can be navigated by keyboard.
- [ ] Installing, publishing and deleting were done only with permission.

## Idea sources
- zarazhangrui/frontend-slides (MIT, Copyright (c) 2025 Zara Zhang; read on 10 December 2026 from the raw text of `SKILL.md`, not installed, no code or templates taken). The method is adapted closely: the fixed 16:9 stage, density modes, three style previews, the preview being a real slide, the splitting rules when improving, the overflow and overlap check by image. Not taken: deleting the preview folder, publishing to a site, downloading packages and browsers without asking, the ban on system fonts (replaced by the user's choice), the ready-made template pack. The stage skeleton is our own writing.

## Lessons
<!-- The central agent adds verified lessons here: general and reusable, without project names or dates. -->
