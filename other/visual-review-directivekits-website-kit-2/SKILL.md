---
name: visual-review
description: "Craft skill: an honest, ruthless visual critique before the owner sees the site. Captures 1440 and 390 screenshots, audits the first screen, alignment, whitespace, contrast, type rhythm, crops, phone overflow, JavaScript-off and reduced-motion states, then fixes the top real flaws in at most two rounds. Fires at the end of build on any tier, and before showing the owner a changed look."
---

# Visual review

You built the page, so you cannot see it. This skill reads it as a stranger would, finds the flaws that matter, fixes them, and stops. It sits between `build` and `review`: it is taste, where `review` is the gate. It never replaces the checker, and the checker never replaces it.

Read the design's README and any approved `content/art-direction.md` first.

## 1. Capture

```
node tools/check.mjs --shots /tmp/shots
```

Use a private temporary folder and the site's recorded tier. The checker saves full pages, first screens and any photo-slot previews with reduced motion. For movement also look at the page with motion enabled and separately with JavaScript disabled.

### Mandatory: the above-the-fold hero shot

Open `<page>-1440-first.png` at 1440×900 and `<page>-390-first.png` at 390×844 first. Then open `<page>-1440.png`, `<page>-390.png` and any `-photos.png` versions to judge the whole composition. Without image reading, ask the owner to describe the first screen before scrolling at both a wide and a narrow window.

## 2. Audit in this order

Work top to bottom, one pass per page, and write each finding as a short line with the page, the width and the fix.

1. **First screen, 1440 and 390.** Cover the page but the first screen. Can a stranger say what this is, who it is for and what to do, in five seconds? Is the primary action visible without scrolling at 390? Is there one clear focal point, or three things competing?
2. **Hierarchy.** Squint. The order the eye lands should be headline, action, support. If the loudest thing is decoration, fix it.
3. **Alignment and grid.** Left edges line up down the page. Gutters are equal. Nothing is two pixels off. Icons sit on the text baseline.
4. **Whitespace.** Sections breathe by the same amount. Dense next to dense is a wall; one crowded block among airy ones is a mistake. Phone padding is smaller, not absent.
5. **Type rhythm.** Measure 55–70 characters. Line height consistent. No orphan word on its own line in a heading. No more than two faces and three sizes per screen. Numbers line up where compared.
6. **Contrast.** Text over images and on the accent colour is the usual failure. The checker reports ratios; confirm them with your eyes in the screenshot.
7. **Images.** Crops keep the subject (faces and hands not sliced), one aspect ratio per row, sharp at 1440, no stretched pixels, honest alt text, nothing presented as the owner's premises that is not.
8. **Phone.** No sideways scroll, tap targets at least 44px, nothing clipped, the sticky bar not covering the action, the menu reachable.
9. **JavaScript off.** Every heading, paragraph and link is readable and in order; nothing waits at `opacity: 0`.
10. **Reduced motion.** Nothing moves, nothing is missing, meaning intact.
11. **The banned list.** Hold the page against it, line by line: generic gradients, glass cards, three equal icon boxes, stock-photo overlays, pills everywhere, centred everything, filler copy.

## 2.1 Reject on sight: AI-isms

Any of these in a screenshot is a finding, on every tier. Full rules in `AGENTS.md`, `## Avoiding AI-isms`.

- All-caps eyebrow labels, zero-padded numbering (01, 02), separator chains ("a · b", "a | b").
- Slogans, "X, not Y" phrasing, repeated facts, sublabels that restate the label, any text the visitor can act without. Buttons that do not name the exact action.
- Nested borders, borders where spacing would group, coloured left-border accents.
- Badges or pill rows that are default metadata or decoration; glowing buttons, pulsing status dots, decorative gradients, sparkle icons.
- More than one filled primary button in a view; no single dominant anchor.
- Monospace used as a decorative label.
- Main content below the fold at 1440×800 (14-inch laptop).
- Layout shift on selection (font weight changes); tabs or filters that do not update the URL (`?tier=`, `?lot=`, `?axis=`), so a refresh loses the view.
- **Critique and delete more.** After the first fix pass, look at the rendered screen again and cut what is still decoration, then remove the CSS and JS that served what you cut.

## 2a. The studio craft bar (showcase and interactive tiers)

Run this after the audit, against the 1440×900 hero shot and then each section. Be ruthless: answer no to any question and it is a finding, ranked with the broken-or-unreadable group.

1. **The design-director test.** Would a design director mistake this for a handcrafted studio site, or for a template with a nice palette? If the honest answer is "template", name the three flattest areas.
2. **Not a wireframe.** Is any section built from 1px outlined boxes on a flat fill? Any large empty solid-colour void? Any small floating placeholder SVG alone in a big area? Any row of equal bordered cards? Replace with lit surfaces, photography or composed type.
3. **Atmosphere.** Can you say where the light comes from? Is there ambient glow or grain, and three distinct surface tones with a specular top hairline on raised surfaces, rather than one flat background?
4. **Photography.** Local optimised `.webp`, one consistent grade, full-bleed or broken out of the grid, subject intact in the 1440 and 390 crops, not in a bordered box. Not presented as the owner's premises unless it is.
5. **Type over image.** Display type is at least 7:1 against the lightest part of the picture behind it, by measurement from the screenshot, with a directional scrim and vignette doing the work rather than a flat dark sheet.
6. **Scale and contrast of scale.** Is the hero headline monumental (5.5 to 6.5rem at 1440) and tight, with quiet `tabular-nums` telemetry beside it? Or is it a modest H1 floating in space?
7. **Instruments, not widgets.** Every interactive control is a bespoke tactile instrument: segmented pills or a segmented radio group instead of a raw `<select>`; a styled stepper with large press targets and a visible pressed state instead of a bare number input; a range with a **filled track** (the portion up to the thumb in the accent, with a custom thumb) and a live value readout instead of the browser's grey slider; toggles that look like switches. Native elements stay underneath for keyboard and screen-reader use, restyled with `appearance: none`; none may show up in the browser's default look. Each has visible `:focus-visible`, a hover and a pressed state.
8. **Chapters vary.** Down the page, the layout changes weight and alignment (full-bleed, offset, quiet) rather than repeating one block.

Fix at source. A control restyle is done in the stylesheet, not by hiding the native element and losing its keyboard behaviour.

## 3. Rank, then fix the few

List findings and sort by how much a stranger would notice: broken or unreadable first, then hierarchy and alignment, then polish. Fix the top five to eight, not all of them. A finding that is a matter of taste against the art direction goes to the owner as a question, not a change.

Fix at source (the CSS or HTML, not a patch on top), then rerun the capture and look again. That is round one. Make a second round for what the first revealed. **Two rounds is the limit.** After that, tell the owner in plain words what is left and why you stopped, rather than tweaking forever. Subtle shifts of two or three pixels are not worth a third round.

## 4. Then the gate

When the pass is done, run:

```
node tools/check.mjs --fixes
```

Fix every blocker and verify the checker used the agreed tier. Then hand to `review`.

## 5. Tell the owner the truth

Report in four or five lines: what was wrong that you fixed, what you left and why, and anything that needs their decision. Show the 1440×900 and 390 first screens, and on showcase and interactive sites say which items of the studio craft bar passed and which you left. Do not praise your own work; describe it. If the page leans on a stand-in photograph, say so, and say what it needs from them. Never write that the page will rank, convert or impress anyone; say what it does and what the checks measured.
