---
name: design
description: "Design a LinkedIn visual in the company's visual system: lock the claim and the parts it shows, count every number from its source and write the command down, show the storyboard in chat and wait, build the composition in HTML, render it and read the render before handing it over. Three variants resolved at stop 0: poster makes the static image at 2x, gif makes the animated infographic that builds in place and loops, motion makes a 20 to 25 second vertical video that opens and closes on the finished poster. Not for: the words of the post (write), what to publish and when (content-plan), a slide deck, a sales one-pager or the website."
when_to_use: "'fammi il visual', 'fammi un poster per il post', 'fammi l'infografica', 'fai un video per linkedin', 'animalo', 'trasformalo in una gif', 'rifai il render', 'cambia il titolo e rifai il render', '/design'. Fires on a post that write produced, on a framework the operator wants shown, or on a piece already on the desk that needs a change and a new render."
goal: "One claim in, one visual out that a reader follows on a phone, every number on it counted."
outcome: "12-workspace/01-workstreams/content/02-artifacts/visuals/{slug}/: index.html, assets/, renders/{slug}-poster.png, renders/{slug}.mp4 for motion and gif, renders/{slug}.gif for gif, and README.md with the storyboard and the command behind every number. Or a STOP record in .claude/skills/design/memory.md"
audience: prospect
inputs:
  required: [subject]
  recommended: [variant, post, numbers, author, slug]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: []
version: 1
last_updated: 2026-11-22
model: sonnet
---

# design, the visual half of a post

A visual is a claim the reader checks with their eyes, so every number on it is counted before it is drawn and the render is read before it is handed over.

## How it works

### Stop 0, the variant and the memory

| Variant | What it produces | Schema |
|---|---|---|
| `poster` | the static image of the piece, 2160 x 2700 | [[.claude/skills/design/variants/poster.md]] |
| `gif` | the animated infographic, 1080 x 1350, built in place, then a loop | [[.claude/skills/design/variants/gif.md]] |
| `motion` | the vertical video that opens and closes on the finished poster | [[.claude/skills/design/variants/motion.md]] |

A request that names no format is `poster`: the copy comes first, then the static poster, then the motion. "Video" is `motion`, "gif" or "animata" is `gif`. The variant file is the only variant file the run opens. Then read [[.claude/skills/design/memory.md]]: its rows are corrections already paid for.

### Stop 1, the subject

From the post file in `12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/`, or from the operator: **the claim in one sentence**, the parts the visual shows, and who reads it. A claim that needs two sentences is two visuals.

- The claim is missing: `STOP: subject unresolved`, and ask for it in one question.
- The slug comes from the post file name, else from the claim, in kebab-case. A folder `visuals/{slug}/` that already holds another claim: `STOP: piece exists`, naming the folder, and ask whether to change that piece or take a new slug. The same claim with a change asked is a change: go to stop 6 on the existing composition.

### Stop 2, the grammar

Open [[02-wiki/02-demand-generation/01-context/04-content/visual-system.md]]: the formats, the poster layout, the body table, the diagram elements, the motion rules and the visual content rules. Pick the body from its table by how the information relates. Every later stop builds on this page and on nothing remembered.

### Stop 3, the look

Open [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]], the page the visual system takes its colours, type and logo from: its Colours table, Typefaces and Logo.

- **The page is filled**: each colour role of the visual system takes its hex from the Colours table, the type from Typefaces, the logo from the address in Logo.
- **The page is still a skeleton** (it carries its `What this page is for` block, or the Colours table is blank): build in a neutral set, near-black text on white, one mid grey, one accent, the system font stack, no logo, the author alone in the footer. The storyboard, the README and the hand-over each end with one line: the page that would put the company's look on the piece is the brand guidelines page.
- Colours are never guessed from a screenshot. When the operator asks to take them from the site, read the stylesheet and the font loader as [[.claude/tools/connections.md]] says.

### Stop 4, count, and write the command down

Every number on the visual is read from its source in this run: a file count, a KPI file in `10-data/kpis/`, a CRM field read through the CRM, a sheet. **The command or the file goes into the README beside the number**, so the next render can count again. A number that cannot be counted lives only inside a mock tagged `Example`, or it goes. A number the claim itself rests on with no source: `STOP: number not countable`, naming it.

Then the names: no customer, account or person appears on the visual except the author, per the visual content rules of stop 2. A request to add one is refused in one line that cites the rule.

### Stop 5, the storyboard in chat, and wait

The variant says the shape: the zones of the frame for `poster`, beats with their seconds for `gif` and `motion`. The storyboard shows the claim, the body chosen at stop 2, the words on each zone (the author's own lines, word for word), and each number with its command. **Nothing is built before the operator answers.** A change asked here costs one line; the same change after the render costs a render.

### Stop 6, build

One HTML file in the declared home: a 1080 x 1350 composition, its root carrying `data-width`, `data-height` and, for `gif` and `motion`, `data-duration`. Fonts by `@font-face` from `assets/`, the files of the brand page's typefaces copied there. **The static poster is built first**, and the GIF or the video is built on it.

- The engine is HyperFrames, HTML and GSAP run locally through `npx`, Apache 2.0. The render script turns its telemetry off before the first call, and the first render fills the Render engine row of [[.claude/tools/connections.md]]: HyperFrames, `npx` run locally, telemetry off, `connected`.
- The `object or place` body is a three.js scene with an orthographic camera about 40 degrees down from the front right, labels as HTML projected from 3D anchors and never 3D text, one soft shadow sun and a cool fill, captured frame by frame and encoded with ffmpeg.
- A third party's logo comes from its own site: the site icon at 256 px or the SVG of its header. An SVG with no `viewBox` gets one, or it does not scale.
- A photo cutout is read against the original photo at its silhouette before the render is shown: a matte that flattens a hat or loses a shoulder is the first thing a reader sees.

### Stop 7, verify on the render, never on the HTML

    bash .claude/skills/design/scripts/render.sh <piece-dir> <poster-second> <variant>

It runs the lint, takes the poster at 2x and, for `gif` and `motion`, renders the MP4 and the GIF and prints the probe the variant's gate reads. Then read the render: the poster at full size and at 390 px wide, a frame per beat pulled from the MP4 itself, because the renderer seeks out of order on several workers. Fix the largest visible weakness and render once more before the hand-over. The variant's gate passes or the piece goes back to stop 6.

### Stop 8, hand over

Give the paths of the renders and write the README: the storyboard with its seconds, each number with its command, the render line, and the stop 3 line when the brand page was a skeleton. **A change asked after the render is applied, rendered and shown again**, never argued in chat.

## Output

**Declared home:** `12-workspace/01-workstreams/content/02-artifacts/visuals/{slug}/`, beside `posts/`, one folder per piece:

    index.html          the composition
    assets/             fonts, the author's face, cover.png for motion
    renders/            {slug}-poster.png, {slug}.mp4 for gif and motion, {slug}.gif for gif
    README.md           storyboard, numbers and their commands, how to render again

**STOP records**, printed in chat and appended as `YYYY-MM-DD | slug | reason` under `## STOP records` of [[.claude/skills/design/memory.md]]:

- `STOP: subject unresolved` when the claim, the parts or the reader is missing.
- `STOP: piece exists` when the slug's folder holds another claim.
- `STOP: number not countable` when a number the claim rests on has no source this run can read. Name the number.
- `STOP: render failed` with the engine's error, verbatim.

## References

- The poster variant: [[.claude/skills/design/variants/poster.md]]
- The gif variant: [[.claude/skills/design/variants/gif.md]]
- The motion variant: [[.claude/skills/design/variants/motion.md]]
- The render and check script: [[.claude/skills/design/scripts/render.sh]]
- The grammar of the visuals: [[02-wiki/02-demand-generation/01-context/04-content/visual-system.md]]
- The colours, the typefaces and the logo: [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]]
- How a site's stylesheet is read: [[.claude/tools/connections.md]]
- What this skill has learned: [[.claude/skills/design/memory.md]]
