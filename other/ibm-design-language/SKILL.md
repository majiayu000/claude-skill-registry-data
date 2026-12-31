---
name: ibm-design-language
description: "Use when designing or reviewing IBM-branded communication or a surface that explicitly follows IBM Design Language, covering its principles, 2x Grid, IBM Plex typography, color palette, icons, pictograms, illustration, photography, layout, and data visualization; use Carbon for digital product UI."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# IBM Design Language

This skill turns the official IBM Design Language guidance read on 2026-12-23 into rules for an agent. It is an original summary for this library, not an IBM publication or certification. It covers the brand and visual language; the Carbon skills turn that language into digital product guidance and code.

## Scope and precedence

- **Choose the system explicitly.** Apply this skill only when the user or product has chosen IBM Design Language, IBM Carbon, or an IBM-branded expression. It is not the default for a generic interface.
- **Use the right layer.** IBM describes IBM Design Language as the visual expression of its brand, including color, type scale, the grid, and more. Carbon translates that language into code for digital experiences. Use this skill for IBM-branded communication, editorial and campaign work, and the design rationale behind a product; use `carbon-design-foundations`, `carbon-components-and-patterns`, `carbon-content-design`, `carbon-react`, and `carbon-visual-review` for digital product UI.
- **One visual owner.** When a surface adopts IBM Design Language or Carbon, its rules replace the `tob-*`, `toc-*`, and Spectrum visual values. Never blend two families' colors, type scales, grids, radii, or icon systems on one surface.
- **Precedence.** User requirements and the product's accessibility contract come first; then the official IBM page for the installed or current system; then this summary. If the official guidance disagrees with this file, follow the official source and record the difference. Do not invent an IBM value for a gap.
- **Out of scope.** IBM logos, brand marks, and licensed asset files are not reproduced here, and this skill does not grant rights to use them. Use approved brand assets and check their usage terms. Digital component APIs and Web accessibility behavior belong to their named owners below.

## Philosophy and principles

IBM's point of view describes design as guidance from "here" to "there" and says every experience should produce time saved or time well spent. Its four principles are the review vocabulary; the questions below summarize how to apply them:

| Principle | What it asks of a design |
|---|---|
| Carefully Considered | Is this IBM to do, and is it essential? Is every element useful? Was everything gratuitous removed? Does it respect the user's time? |
| Uniquely Unified | Would the work still feel like IBM without the logo? Is the system repeatable and reusable, while the execution still has distinction? Do related experiences reinforce each other? |
| Expertly Executed | Is the craft visible in every detail? Can the work be improved? Is the team using its time and talent well, and is it doing more with less? |
| Positively Progressive | Does it advance the user's understanding or task? Does it remove friction, add confidence, and leave something better than it found it? |

These principles are criteria for judgment, not permission to add decoration in the name of distinctiveness. In review, name the specific decision that serves or contradicts a principle.

## 2x Grid

The 2x Grid is the geometric structure behind IBM typography, layout, icons, and illustrations. Its core move is to divide or multiply by two.

- Start with the content, then choose a grid that serves it. Divide the live area into 2, 4, 8, 16, 32, or 64 columns as the medium and content require. Within a given layout, keep equal rows and columns and stay with the chosen structure.
- Margins separate content from the canvas edge. When a margin is present, divide the live area, not the canvas boundary. Add gutters only when content needs more separation; if gutters are present, redistribute the grid so columns and rows stay equal. Align type to gutters rather than to canvas divisions.
- **Use the 8px mini unit for software product and Web.** Other media choose a mini unit by viewing distance and legibility: the official table begins at 2mm for handheld print, then 4mm at arm's reach, 8mm for posters and small signage, 16mm for human-scale print, 32mm across a room, and 64mm across a street. Do not carry the 8px screen unit into print.
- For advanced editorial typography, a baseline unit derived from leading may govern vertical rhythm. Use the 8px mini unit for the grid and a baseline grid for text if a hybrid is useful.
- Build spatial relationships from base-unit multiples of `1x, 2x, 3x, 4x, 6x, 8x, 10x, 12x`. Use common image and container proportions; IBM's grid page lists `16:9`, `4:3`, `3:2`, `2:1`, and `1:1`. Carbon's UI grid also lists portrait `2:3`. Measure width to columns and let height follow the chosen ratio.
- For the standard 1920x1080 video grid, IBM specifies a 7.5px mini unit, 30px layout increments, and 8 columns by default, with 16 columns optional. Use the published video template rather than importing screen or print units.
- Page-specific screen columns, breakpoints, gutter modes, and spacing tokens are owned by `carbon-design-foundations`.

## Typography

IBM Plex is IBM's corporate typeface. Its design, spacing, and scale choices carry much of the IBM character, so do not replace it with a generic face on an IBM surface.

- **Families:** IBM Plex Sans, Serif, Mono, and Condensed share the family system. Use Mono for code and technical strings, not as a decorative text face. Use the available weights and italics as designed; do not synthesize styles.
- **Alignment and rhythm:** Flush-left copy is IBM's standard because it gives the eye a strong alignment to follow. Keep tracking open; Plex is designed to breathe, so do not tighten it. Set leading to fit size and reading length. Avoid typographic "belt and suspenders": multiple emphasis styles on the same phrase. Keep ragged edges, orphans, and widows under control, and keep line lengths comfortable. In containers, add trailing space so text does not run edge to edge.
- **Hierarchy:** Use contrast by weight or scale for titles and subtitles, and keep them short. Stacking a headline over two or three lines is acceptable when it makes a compact reading unit. Do not create hierarchy by mixing several unnecessary styles.
- **Universal scale:** The IBM type scale starts from a 12px base and defines sizes and matching line heights across the full range. Use a curated set for the medium rather than picking an arbitrary size. The Carbon skills own Web and product type tokens; the IBM Design Language page owns the universal and large-format scales.
- **Script adjustment:** For Chinese, Japanese, Korean, Thai, Devanagari, and Arabic, reduce point size to 95% of the default scale and keep the default line height. The default scale covers Latin, Cyrillic, Hebrew, and Greek. Check the script in the rendered output rather than assuming one size fits every alphabet.
- **Large formats:** For posters, signage, and large digital canvases, apply the official scale multiplier for viewing distance and artboard size instead of enlarging a few sizes by eye. The IBM page gives separate print and digital guidance and large-format tables.
- **Color of type:** Keep running text neutral. Core blue marks links and primary actions; reserve other colored type for semantics such as warnings, alerts, or code. Contrast and non-color cues are accepted under `web-accessibility-and-themes`.
- **Copy mechanics:** Case, punctuation, terminology, and sentence craft belong to `carbon-content-design` and IBM Style. Typographic alignment, spacing, and scale belong here.

## Color

The IBM palette is built around blue and cool neutral gray. It is broad enough for expressive work and disciplined enough to keep software UI quiet.

- **Structure:** Ten hue families each run through ten grades from light to dark: red, magenta, purple, blue, cyan, teal, green, cool gray, gray, and warm gray, with black and white as anchors. Grade 10 is lightest and 100 is darkest. Use the published IBM palette values, not a near-match from another system.
- **Balance:** Let grays, black, white, and the blue family dominate an experience. Bring in other hue families sparingly, with a specific purpose. Grays create layers and structure; color carries action, state, or a deliberate expressive moment.
- **Action blue:** Core blue is the primary action color across IBM products. Carbon's White theme maps its main interactive token to Blue 60 (`#0f62fe`). Do not arbitrarily substitute another hue for primary actions.
- **Gradients:** Blend within an accepted color family, using grades around 30-60 for a vibrant gradient that works on light and dark grounds. Do not blend colors more than two grades apart, do not use more than two colors in a gradient, and do not blend colors from unrelated families. The official palette guidance explicitly asks designers to avoid greens with reds, magentas, or purples, and teals with reds or magentas, except where a specific use such as data visualization requires it.
- **Color in UI:** IBM's own UI guidance says to use color tokens and themes, not raw palette values, and to keep grays dominant with core blue for primary actions. The complete four-theme, token, layer, and inline-theme rules are owned by `carbon-design-foundations`.
- **Contrast:** Color is never the only carrier of meaning. Measure real foreground/background pairings, including the lowest-contrast part of any gradient. Thresholds and theme acceptance are owned by `web-accessibility-and-themes`.

## Iconography and pictograms

IBM's iconography has three jobs, and they are not interchangeable:

| Type | Job |
|---|---|
| UI icons | Small, functional symbols for navigation, actions, forms, toolbars, and media controls in an interface. |
| App icons | Product or tool identification in catalogs and desktop or mobile environments, including larger expressive moments. |
| Pictograms | Broader concepts, categories, and narratives in presentations, marketing, Web, merchandise, signage, and large graphic moments. |

Every type is **engineered** (precise grid, shapes, angles, radii), **clear** (only the elements needed for one idea), and **nimble** (light, balanced, not heavy-handed). Pictograms come in productive and expressive forms: simple linework is the default for most contexts, while expressive pictograms are reserved for moments that need more visual impact.

Use the official IBM UI, app, and pictogram libraries at the intended size and role. Do not draw a lookalike icon, mix icon families, or turn a functional UI icon into a large decorative illustration. Accessible naming and control behavior follow the owning component and `web-accessibility-and-themes`.

## Illustration, photography, and layout

- **Illustration has a job.** It should make a concept, product, or service easier to understand, not fill space. IBM's illustration principles are engineered, clear, nimble, diverse, and delightful: systematic geometry, only essential elements, light composition, inclusive representation, and a little appropriate wit. Choose one published style for the need: line (precise and narrative), flat (bold, colorful, graphic), isometric (depth for systems and processes), or hybrid UI. Keep one style coherent within a set and use an approved kit.
- **Photography shows real work.** IBM recognizes three purposes: reportage of the working world as it actually is, portraiture that treats professionals with equal stature and craft, and still life that reveals products and ideas clearly. Choose photographs for context and authenticity, and let them support the story rather than overpower the task. Check caption and consent obligations with the brand owner.
- **Layout balances three traits.** *Essential* layouts remove anything gratuitous, use ample negative space, and make the message obvious. *Dynamic* layouts use asymmetry, contrast, tension, and movement purposefully. *Engineered* layouts align every element to the 2x Grid and to one another, repeating measures and proportions for a reason. Most product UI should express these traits through quiet, systematic Carbon layout rather than experimental art direction.

## Data visualization

IBM's data-visualization criteria are **understandable, essential, impactful, consistent, and contextual**. Show the message at a glance and remove decoration without removing meaning. Choose a visual model that fits the question. Use clear titles, labels, filters, and affordances so the reader can move from overview to detail. Preserve numerical integrity: proportions, axes, scale, and encodings must match the values. Match the level of complexity and detail to the audience and setting. Carbon's data-visualization palette is a curated subset of this IBM palette; for chart selection, palettes, and accessible chart implementation on a Carbon surface, use `carbon-data-visualization` and the product's Web accessibility owners.

## Motion handoff

IBM's animation guidance asks motion to be effective, concise, simple, and engineered; Carbon distinguishes productive motion for task focus from expressive motion for significant moments. Do not set durations, curves, or reduced-motion behavior from this summary. `interaction-motion` owns all motion rules and holds the attributed Carbon motion reference.

## Review prompts

- Could the logo or IBM name be removed without losing the system's character? What specifically still says IBM: the grid, type, color discipline, icon system, or composition?
- Is anything present only to fill space? Remove it and check whether the message becomes clearer.
- Do all elements align to one chosen grid and one spacing rhythm? Is type clearly Plex and drawn from an appropriate curated set?
- Does blue signal action or brand purposefully rather than decorate? Are other hues restrained and semantic? Are color combinations from the approved families?
- Does the piece use one icon and illustration style at the right role and size? Is representation deliberate and inclusive?
- If data is shown, does every scale and mark preserve the meaning of the numbers?

## Related skills

- `carbon-design-foundations`: the Carbon translation into grid breakpoints, tokens, themes, type sets, spacing, and motion handoff for digital UI.
- `carbon-components-and-patterns`: when and how to use Carbon component families and product patterns.
- `carbon-content-design`: UI voice, grammar, action labels, error copy, empty-state copy, and inclusive language.
- `carbon-react`: React implementation with `@carbon/react`.
- `carbon-web-components`: Web Components implementation with `@carbon/web-components`.
- `carbon-data-visualization`: Carbon chart types, anatomy, palettes, legends, and dashboards.
- `carbon-for-ai`: Carbon for AI transparency and explainability.
- `carbon-getting-started`: design kits and contribution context.
- `carbon-v11-migration`: migrating an existing Carbon v10 product to v11.
- `carbon-visual-review`: evidence-based review of a rendered Carbon surface.
- `interaction-motion`: timing, easing, interruptibility, reduced motion, autoplay safety, and the attributed IBM Carbon motion reference.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-tables-and-filters`, `web-responsive-and-input`: Web behavior and accessibility.
- `tob-*`, `toc-*`, and the Spectrum skills: alternative visual systems, not additional inputs on an IBM surface.

## Sources

Official sources consulted on 2026-12-23 (Asia/Shanghai):

- [IBM Design Language](https://www.ibm.com/design/language/)
- [Point of view](https://www.ibm.com/design/language/philosophy/pov), [Principles](https://www.ibm.com/design/language/philosophy/principles), and [2x Grid](https://www.ibm.com/design/language/2x-grid)
- [Typeface](https://www.ibm.com/design/language/typography/typeface), [Type basics](https://www.ibm.com/design/language/typography/type-basics), and [Type scale](https://www.ibm.com/design/language/typography/type-scale)
- [Color](https://www.ibm.com/design/language/color)
- [Iconography overview](https://www.ibm.com/design/language/iconography/overview), [Illustration overview](https://www.ibm.com/design/language/illustration/overview), and [Photography overview](https://www.ibm.com/design/language/photography/overview)
- [Layout overview](https://www.ibm.com/design/language/layout/overview), [Data visualization overview](https://www.ibm.com/design/language/data-visualization/overview), and [Animation overview](https://www.ibm.com/design/language/animation/overview)
- [Carbon: Designing overview](https://carbondesignsystem.com/getting-started/designing/overview) for the relationship between IBM Design Language and Carbon.

Some IBM Design Language pages were last updated on 14 December 2026. IBM Design Language and Carbon are living references; recheck the live pages and the installed Carbon version before relying on a value, font release, or asset.
