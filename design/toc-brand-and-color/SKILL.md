---
name: toc-brand-and-color
description: "Defines the light-theme ToC consumer mobile brand, imagery, and color system, including brand signatures, palette values, tested contrast, and color proportions; use it as an optional finishing brand layer for App or H5 visual decisions, not as a complete web or native App experience guide."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Brand and Color for ToC Consumer Mobile

## Scope and handoff

- Use this skill for visual direction, interface composition, marketing key visuals, and visual review in ToC consumer products on mobile App and H5. It defines only pure visual standards for the light theme. Source markers in this skill resolve to the source table owned by `toc-visual-review`.
- Inputs: product type and brand goals, target mobile canvas (default 390), content type (marketing, content feed, tool, or data), existing brand assets, and visual constraints.
- Outputs: a light visual direction, confirmed and re-tested visual roles, and visual-review feedback covering brand signatures, imagery and materials, palette, type scale, spacing, radii, icons, charts, density, rule priority, and self-check results. `toc-typography-and-layout`, `toc-shapes-surfaces-icons`, `toc-data-viz-and-density`, and `toc-visual-review` own the detailed sister rules.
- This is an optional light brand layer that finishes visual decisions. Complete browser-H5 experience belongs to `web-task-flows-and-states`, `web-tables-and-filters`, `web-forms-and-recovery`, `web-keyboard-focus-and-dialogs`, `web-accessibility-and-themes`, `web-responsive-and-input`, `web-permissions-and-trust`, and `web-review-and-handoff`; motion, browser capabilities and permissions, and responsive behavior are outside this skill.
- For native App experience, start with `app-experience-foundations` and use the relevant `app-*` skills for interaction and platform rules; `app-visual-roles-and-icons` owns the dark, high-contrast, and reduced-transparency baseline. This skill may add a light brand skin, but its baseline contrast and color-pairing rules remain required visual inputs. It does not replace dark/high-contrast visual decisions or behavioral acceptance. Native control sizes and platform semantics stay with the relevant `app-*` skills or the existing design system.
- For visual handoff and machine-readable token export, follow the root README's [Visual role and token handoff](../../../../README.md#visual-role-and-token-handoff) section; this skill defines light visual roles and values only. Implementation belongs to `code-clarity-and-types`, `error-handling-and-diagnostics`, and `code-change-practices` as applicable.
- The scope is deliberately "what should it look like?" Component structure, sizes, variants, and states are out of scope: buttons, inputs, forms, validation, radios, checkboxes, switches, selectors, lists, top/bottom navigation, tabs, dialogs, drawers, notifications, light hints/toasts, cards, filters, tags, badges, avatars, progress, and empty/error/loading pages.
- Also excluded: interaction feedback (hover, pressed, focus, disabled), motion, full experience-level accessibility compliance (baseline contrast for text, graphics, and backgrounds remains in scope), keyboard and screen readers, ARIA, responsive breakpoints and multi-device adaptation, dark mode, internationalization, copywriting, font licensing, code and CSS variables, component APIs, framework or component-library selection, and design-token JSON.
- "Card-like carrying surface" refers only to its fill, boundary, corner radius, and padding as a surface-whitespace baseline. It does not define card parts, variants, states, or interactions. Density expresses content character; it is not a responsive rule switched by screen width.
- The default palette is proportioned against a 390 pt-wide mobile canvas; unit conventions are in `toc-typography-and-layout`. All visual values are design recommendations, not platform mandates, except general principles explicitly attributed to a source.

## Positioning and principles

The default visual persona is "electric iris on a warm, gentle ground": warm neutrals carry content, saturated iris purple creates the memory point, a little peach-apricot supplies warmth, and large headings, close-up imagery, and rounded forms carry expression. It is more emotional and brand-opinionated than a ToB interface, but never trades clutter or unrelated ornament for "energy."

**One-line direction:** like a mass-lifestyle magazine with a powerful cover. A clear protagonist at first glance, effortless reading at second glance, and a small brand gesture only at third glance.

1. **Protagonist before hierarchy.** Each viewport has one highest-priority visual landing: main headline, key visual, or primary data. Other content recedes through type scale, spacing, and whitespace. The first screen cannot have two key visuals with comparable area, saturation, and contrast.
2. **Brand through repeated signatures, not logo spam.** Fix two or three of "electric iris purple + peach-apricot accent + open thick arc rings + fine grain" as memory cues. Do not introduce a new primary color, illustration school, or icon style on one page.
3. **Warm grounds, large color fields, small high-saturation accents.** Keep large planes on soft off-white, white, or light purple; concentrate brand color in key visuals, a few large blocks, and critical accents; keep peach-apricot very small. Large high-saturation areas must not exceed one-third of the viewport.
4. **Rounded without sagging.** Give large carrying surfaces radii of 16-24 for warmth and details radii of 4-8 for crispness. Hold large headlines with weights 700-800, creating the tension of "rounded shapes x crisp typography."
5. **Images supply emotion; the grid supplies order.** People, scenes, and tactile materials can be bold; type, icons, data, and whitespace follow one grid. Ornament stays behind content.
6. **Unity matters more than quantity.** One refined close-up beats three mediocre collages; one line-art set beats mixing line art, skeuomorphism, and 3D expressions. When assets are limited, preserve image quality and type contrast and remove ornament instead of squeezing body space.

## Brand signatures and imagery

### Logo and signature motifs

- **Signature:** lead with B500 iris purple and second with A500 peach-apricot. Auxiliary graphics are limited to open thick arc rings (6-10 pt stroke, 15-25% opening, 72-160 pt diameter), dots (12-32 pt), and short thick blocks (2:1-4:1 aspect ratio). Actively use at most two of these classes per screen; do not place ornament in every corner.
- **Logo form:** prefer a monochrome wordmark or horizontal symbol + short wordmark lockup. On off-white or white use Ink900 or B700; on a B500 solid use white. Never add gradient, stroke, shadow, or glow to a logo.
- **Clear space and minimum size:** let x be the wordmark's initial cap height or the standalone symbol height; reserve at least 1x on every side. Wordmark height must be at least 20 pt and symbol height at least 24 pt. Below those sizes use only the symbol or monochrome wordmark, not a forced full lockup.
- **Frequency and placement:** show the logo once per screen. On long pages show it once at the opening and once at the close; sustain recognition between them with signature color and arc rings. Default left alignment on the layout guide. Romantic or celebratory themes may center it, but only one logo focal point is allowed in frame.
- **Background control:** place the logo on a solid, controlled light ground, or smooth gradient. On photography it requires a sufficiently wide monochrome plate or sufficiently dark local mask; never let the wordmark span high-contrast detailed texture.

### Choose an image medium

| Medium | When to choose | Visual treatment | Limits |
|---|---|---|---|
| Photography | Need real people, lifestyle, food/product tactility, or a credible scene | Natural light or simulated warm directional light; close-up, real materials, clear hierarchy; warm highlights, slightly purple shadows, orange-pink skin | At most one same-style photography group per screen; no unrelated generic corporate stock; no more than two filter layers |
| Illustration | Explain an abstract idea, light emotion, editorial narrative, or support data | "Soft Pop": large rounded contours, plump forms, a few thick lines (2-3 pt), 3-5 color blocks; optional 2-4% grain | Keep stroke weight and light/dark logic consistent within one region; no hair-thin highlights or mixed realistic shadows |
| 3D | Need tactility, a refined product protagonist, festive surprise, or premium materials | Choose one or two of soft vinyl, matte ceramic, satin glass; soft light from upper left, clear contact shadow; the object may cross its boundary by 8-16% for tension | Max one 3D protagonist per screen; no chrome, neon outlines, or stacked plastic effects; do not mix with realistic illustration in one group |
| Type as image | Event names, brand manifestos, short highly memorable headlines | Large 700-800 weight, tight leading, solid or controlled-gradient ground for a poster feel; letters occupy 35-55% of the frame | Max two lines; only a solid or photo mask as ground; no inner shadow or emboss on glyphs; never turn body copy into graphics |
| Flat collage | Youth events, city/editorial features, column transitions | 2-4 planes, arc rings, cut-paper edges, and one key image; primary colors limited to the B/A/neutral families | Collage elements cannot cover body copy; one collage group per viewport; do not let several objects compete as protagonist |

### Photography, illustration, 3D, and texture

- **Light and color:** prefer directional daylight or warm bedside-lamp light. Warm highlights 4-8% toward yellow-red, tint shadows purple 2-4%, and keep skin from turning green, gray, or cyan. Raise overall saturation 5-10% above neutral; avoid muddy gray HDR and plastic skin smoothing.
- **Composition:** place eyes near the upper third line; the person or product protagonist occupies 45-65% of the frame. When a title overlays the image, reserve a clean, low-information area of 28-40% beside or above it.
- **Protect the protagonist:** never crop the top of a head, shoulder line, hands, or a product/package mark; do not cut through joints, eyes, or package text. With several people, set one clear protagonist and have the others step back or dim.
- **Photo selection:** judge emotion and eyeline first, then whether color connects to B500/A500. Keep color temperature and saturation variations among photos on one screen within one grade. Choose one high-quality close-up over three images in different light.
- **Soft Pop illustration:** round oversized shapes and weighty contours; 2-3 pt strokes with round caps and corners; main colors B200/B300/B500, supporting colors A300/A500 and Canvas, dark only Ink900. Shadows are pure-color offsets of 4-8 pt, never blurred. Grain covers color blocks, never type.
- **3D objects:** one protagonist, two to three large form planes, clear key light and contact shadow; use only one material-contrast pair, such as matte body plus satin small accessory. Keep the background clean monochrome or finely grained gradient; volume comes from light, not outline.
- **Do not mix styles:** never show realistic 3D, cyber neon, fine hand-drawn lines, pixel art, and emoji together on one screen. Do not use proprietary characters or icons from platforms or third parties as your own brand assets.

### Backgrounds, gradients, texture, and decoration

| Technique | Specification | Use and boundary |
|---|---|---|
| Warm canvas flat fill | Canvas #FAF6F0, or white #FFFFFF as the next layer | Default for content pages. Keep continuous body copy, grouped information, and number-dense regions on flat light grounds |
| Brand solid block | B500/B600 or B700; may occupy 18-32% of the first screen | Key-visual background or one strong rhythm section; no long body on B500. The applicable density and area budgets still control |
| Iris Twilight gradient G1 | 135°, #392BB0 0% → #5B4BFF 55% → #705CFF 100% | Only Hero or one brand section; white text only on headings at least 28 pt and weight 700+; max one large-area gradient per screen |
| Peach-apricot haze G2 | Top-right radial, #FFE9E1 0% → #FAF6F0 72% | Low-intensity atmospheric ground with Ink900; do not place under charts or body copy where it casts color |
| Photo mask G3 | 180°, rgba(32,24,50,0) 0% → rgba(32,24,50,0.72) 100% | Only over a photo's lower edge to support white text; for central support darken the whole area 35-45% |
| Grain texture | Final overlay 2-4% opacity, 1-2 pt grain diameter, monochrome | Only on brand solids, gradients, or illustration color blocks; never over body, numbers, or icons, and no dirty full-screen aging |
| Decorative shapes | Max two per module and three total on the first screen; solid opacity 8-20%, or pure-color thin lines/thick arcs | Only in whitespace or image overflow; may be cropped 25-50% from an edge; cannot cover or cut type or impersonate data graphics. A density mode can impose a stricter cap |

- **Gradient discipline:** at most 2-3 stops; hue shifts limited to the B family or adjacent A100 → Canvas. No rainbow, mirror grid, or fluid noise. Never fill body, captions, small icons, or numbers with gradient.
- **Texture discipline:** grain is a subtle printed feel, not a filter. Do not add linen, brushed metal, or repeating Emoji patterns. Chart backgrounds must be pure light grounds.

### Cropping and Hero/Banner composition

- **Output ratios:** full-bleed people/scene Hero uses vertical 4:5 or 3:4; banner uses 3:1; editorial image uses 1:1 or 4:5; wide scene uses 16:9. Scale proportionally and then crop; never stretch.
- **Focus anchoring:** keep eyes, product mark, or action center inside the central 70% subject safety zone. Whatever the container crop, preserve hands, head, action, and product-identifying points. When one image serves as both long thumbnail and full view, do not re-grade it or add a different filter.
- **Type on images:** the title zone must sit on clean whitespace or a G3 mask. The mask begins deepening 24 pt before the top of the text block and extends to 24 pt below its bottom. White type needs a sufficiently dark solid or mask; never rely on a black outline to force legibility.

The following recipes describe a complete immersive Hero at 64-72% of first-screen height. Standard and Relaxed compress Hero to 40-48% or 48-58% per their density table while preserving the same compositional relationships; do not shrink body copy to make it fit.

| Hero recipe | Area and layout | Image/title choice | Avoid |
|---|---|---|---|
| Scene image | Photo fills Hero; Hero is 64-72% of first screen; title lower left, 24 from left and right, 32-48 from bottom | Emotionally strong real people or product scene; Display 44/50 white, max two lines; one absolute focus | Image and title both congested, mask too light, title over high-frequency detail |
| Color-block magazine | Upper 36-44% is a B gradient or B500 solid, warm-ground content below; title left aligned | Display 44/50 or Title XL 36/44 white; white only on a dark block or G1 large title; use Ink900 only on a re-tested qualified light brand ground; one 3D/illustration protagonist may cross the block's lower edge by 8-16% | Rainbow gradients, centered long paragraphs, three same-level selling points inside the block |
| Editorial collage | Title zone about 28% of Hero, lower main-image group 58-62%, remaining 10-14% for top/bottom whitespace and gaps (gap width 8-12) | Max two main images plus one decorative arc ring; one clear protagonist, the other receding as rhythm | Equal-weight multiple images, collage covering type, three visual languages at once |

- **Banner rules:** a 3:1 banner still keeps one title focus and one image action; text within its height is at most two lines. A narrow strip gets only one short title or graphic, never a copied full Hero hierarchy.
- **First-screen boundary:** Standard Hero about 40-48%, Relaxed 48-58%, Immersive 64-72%. If it exceeds its band, the whole block must switch to Immersive; never shrink body copy or padding to force it in.

## Color system

This palette is this specification's custom light-theme baseline, not an Apple or Material default. "Iris purple" and "electric purple" below mean default B primary; every brand is not required to be purple. With an existing brand color, derive the B ramp from the approved brand color as below, preserve light-to-dark order and area discipline, and never keep both default iris purple and another primary brand color.

### Brand and accent ramp

| Tier | Value | Sole use |
|---|---|---|
| B50 | #F1EEFF | Lightest brand ground, light plate behind short slogans; text on it uses B700 |
| B100 | #E3DDFF | Light decorative fill, solid offset sticker shadow |
| B200 | #C9BFFF | Illustration secondary forms, chart background graphics |
| B300 | #A797FF | Illustration secondary forms, decorative shapes |
| B400 | #705CFF | G1 gradient endpoint, illustration highlights |
| B500 | #5B4BFF | Primary brand: Hero solid blocks, main-visual large forms, chart category 1 |
| B600 | #4938DB | Deeper brand fill; solid ground carrying white type |
| B700 | #392BB0 | Brand text on light grounds, line icons and small emphasis, G1 start |
| B800 | #2B2187 | Deep brand graphics |
| B900 | #201865 | Limited deepest brand plane for high-contrast sections |
| A100 | #FFE9E1 | Peach-apricot light ground, G2 radial start |
| A300 | #FFB29C | Illustration secondary forms, decorative dots |
| A500 | #FF745C | Peach-apricot accent: small blocks and the single accent graphic; never carries chart categories |
| A700 | #B83A29 | Deep accent text/symbol on light apricot grounds, short annotations only |

#### Adapting and remapping an existing brand

- **Input and derivation:** the approved primary brand color is required; official existing dark, light-ground, and border values are optional candidates. If absent, derive the full B ramp from the primary by adjusting lightness and saturation at the same hue until the contrast floors below are met, recording final values and their sources. Update Tint/B50/B100 and other light surfaces, borders, shadows, gradients, and chart C1 together; leave no local default iris-purple residue.
- **Preserve and resolve conflicts:** keep neutrals/surfaces, fonts and type scale, spacing grid, radii, shadows, materials, icons, and density rules unchanged. B carries primary brand; A is secondary accent only. Semantic Success/Warning/Error/Info meanings, dark text colors, and light grounds do not change with the brand. If the new brand resembles peach-apricot, semantic, or supporting colors, status regions keep semantic color first and the brand recedes locally to neutral or light ground. Change A to an accent distinguishable from both brand and status, or reduce to one B accent; do not keep a third competing hue. Chart C1, default B500, follows the adapted brand primary; C2-C8 are fixed by default. Only when the brand is hard to distinguish from a category may the visual lead remap the conflicting category alone and record the color order; never fill gaps with semantic colors.
- **Text and marks retest:** use white only on re-tested qualified dark grounds. Default B500/B600/B700 vs white are 5.391/7.312/9.784:1. G1 is for headings at least 28 pt and weight 700+ only; its stops have been deepened so white across the entire ramp is at least 4.503:1. Do not place body copy or small text on it merely because large headings pass. Ink900 only on verified light grounds (white, Canvas, Tint, B50, A100, and similar), never on B500/B600/B700/B800/B900, G1, or other dark brand grounds; small brand text on light grounds uses B700/B800. After a brand change recalculate the same way. If the new primary is below 4.5:1 against white, carry white on a deeper solid or darken the text and verify; otherwise use the primary for decoration only. Icons, boundaries, and graphic marks need at least 3:1 against their actual background; if they fail, use a deeper same-family color or remove the use. A500 is decoration only: never small type, body copy, or status information.

### Neutrals, text, and background roles

| Role | Value | Rule |
|---|---|---|
| Canvas warm canvas | #FAF6F0 | Default page ground; generous gentle whitespace, never a direct ground for low-contrast pale gray type |
| Surface clean white | #FFFFFF | Carrying surface that must lift off the canvas or stay clean; the Canvas/white difference alone forms a first-order layer |
| Tint | #F4EFFC | Group by fill instead of border or shadow; no more than 35% of the same section |
| Ink900 primary text | #231C2E | Headlines, primary body, key numbers; never use pure black #000000 for primary text |
| Ink700 strong secondary | #44394F | Long-form subheads and body passages needing extra weight |
| Ink500 secondary | #5F566C | Supporting sentences, explanations, default line icons |
| Ink300 tertiary | #6D637B | Metadata, axis ticks, timestamp-like short annotations only; never long paragraphs; at least 4.5:1 on white/Canvas/Tint/every semantic light ground, retest on a replacement ground |
| Ink reversed white | #FFFFFF | Only re-tested qualified dark grounds: default B500/B600/B700/B800/B900, Inverse, or sufficient G3 mask; G1 only for large headings; ordinary body and small text return to light ground |
| Line100 subtle divider | #ECE5EF | Thin dividers and chart horizontal grid |
| Line200 regular boundary | #D9D0E1 | Clear outline without calling attention to itself |
| Line300 emphasis boundary | #B9ACC5 | Graphic/content boundaries requiring explicit outline; use sparingly |
| Inverse deep surface | #201832 | Closing brand zones and dark mask bases; a small dark rhythm inside the light theme |

### Semantic colors and checked contrast

| Meaning | Text color | Solid/main marker | Light ground | Rule |
|---|---|---|---|---|
| Success growth | #087A5B | #0F9D79 | #E4F7EF | Only completion, pass, growth, and other positive meanings |
| Warning attention | #8F5300 | #B36A00 | #FFF1D9 | Reminders or risk; never interchange with the peach-apricot decorative color |
| Error error/decline | #C21F3D | #D92D4B | #FFE8EC | Only errors, failure, decline, and other negative meanings |
| Info information | #1F5EDB | #2B6FE8 | #E7F0FF | Neutral tips and reference information; never replaces brand emphasis |

- Each semantic triad is fixed: dark text, primary solid/graphic, light background. The same meaning across the whole screen must use the same color. Semantic color is not used to make a layout livelier, and brand purple cannot replace warning or error.
- Checked main-marker contrast, reported in the order white / Canvas / Tint / own semantic light ground: Success 3.432/3.188/3.039/3.080; Warning 4.218/3.918/3.736/3.784; Error 4.743/4.406/4.201/4.067; Info 4.624/4.295/4.095/4.031, all at least 3:1. Main markers are for graphics or solids, not directly for small text.
- Checked text-color contrast on each own light ground, in Success/Warning/Error/Info order: 4.778/5.532/5.062/4.971:1, all at least 4.5:1. Retest to the same floors after changing a color or light ground.
- Use color by role and meaning rather than memorizing a particular control; the visual role for one meaning stays consistent across the screen [S2].
- Default text: headings/main body Ink900, supporting copy Ink500, metadata Ink300, brand text on light grounds B700. White type only on re-tested qualified dark solids or masks. Never put Ink900 on default B500-B900, G1, or similar dark brand grounds; on a light ground switch to verified dark type such as Ink900 or B700/B800. If a brand ground cannot carry the required text, deepen it and retest before deciding whether white is allowed. Long body copy always returns to dark type on a light ground.
- Default surface hierarchy: Canvas → white Surface → Tint. Separate them with whitespace or slight fill differences. Do not color the whole page with a filter.

### Color proportion and prohibitions

- **Area budgets**, excluding photos and chart data colors: for content-led Standard/Relaxed pages, neutral grounds and surfaces 78-88%, brand solids 8-15%, peach-apricot accent 1-3%, semantic colors combined at most 3%. An immersive brand first screen may relax to neutrals 62-78%, brand solids 18-32%, peach-apricot 2-4%, semantic colors at most 3%. Estimate actual occupied area over the full screen, not the number of palette tiers.
- **Accent cap:** at most one primary brand plus one secondary accent color across a screen, B + A in this specification. Semantic colors appear by meaning, not as decorative accents. No third high-saturation large hue on the same screen.
- **One focal emphasis:** each screen allows one highest-saturation/highest-contrast focus. Large color blocks, bright imagery, and brand grounds cannot compete in three corners at once.
- **Forbidden:** large pure-black grounds and pure-black body text; rainbow gradients and multicolor mirrors; one color carrying different meanings; error red or success green as decoration; gradient body text; long body passages reversed out on B500/A500; A500 as a small body-text color.

## Related skills

- `toc-typography-and-layout`: type, spacing, grids, and surface whitespace; `toc-shapes-surfaces-icons`: radii, depth, materials, and icons; `toc-data-viz-and-density`: chart colors and density; `toc-visual-review`: source table owner, priority, budgets, and self-check.
- Implementation belongs to `code-clarity-and-types`, `error-handling-and-diagnostics`, and `code-change-practices` as applicable; complete experiences and platform behavior belong to the owning `web-*` or `app-*` skills.
