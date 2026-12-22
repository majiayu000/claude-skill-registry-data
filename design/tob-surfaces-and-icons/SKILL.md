---
name: tob-surfaces-and-icons
description: "Use when designing or reviewing ToB surfaces and iconography for enterprise PC Web and admin interfaces, covering shape, radii, borders, shadows and elevation, solid and floating surfaces, material exceptions, and icon sizing, style, color, alignment, and semantics."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# ToB Surfaces and Icons

## Shape: radii and borders

Standard panels use neutral to small radii. Fluent's shape scale takes 4px as default, 2px for small shapes, 8px for large shapes, and 12px for extra-large ones `[S14]`; TDesign's general radius is about 3px, with extra rounding left to the component layer `[S17]`. This baseline converges on the table below; every value is the visible visual radius. The `[S#]` markers in this skill resolve in the official source table owned by `tob-visual-review`.

| Radius (px) | Objects | Selection rule / prohibition |
| --- | --- | --- |
| 0 | Full-bleed images, chart plot areas, dividers, background bands flush with an edge | Objects that should not read as an independent box |
| 2 | Micro legend blocks ≤24px high, geometric marks, very fine inset graphics | Not ordinary containers; do not add a rounded backing to every icon |
| 4 | Default small surfaces, compact frames, embedded image edges | Default for work pages; pairs with a 1px border |
| 6 | Medium surfaces, combined panels, content blocks needing a slightly softer boundary | Use when inner padding is ≥12px; do not stack a large shadow |
| 8 | Large content surfaces, floating layers, cover-image frames | Use sparingly per screen; pairs with E2/E3 floating layers |
| 12 | Large color blocks or large images on brand covers and report title pages | Covers only; regular admin content panels do not use it |
| 999 (fully rounded) | Dots, ring indicators, circular shapes | Never turn a whole information surface into a capsule; never use for long-text containers |

An inset surface's radius must be 2–4px smaller than its outer surface: an 8px outer radius takes a 4–6px inner radius. Do not mix unsystematic radii such as 5, 7, 9, 10, or 14px on one screen. All regular borders are **1px**; only chart annotation lines and illustration outlines may use 2px. Apart from 0.5px high-density chart reference lines, do not introduce fractional borders such as 0.25px or 0.75px.

| Border role | Value | Use | Prohibited |
| --- | --- | --- | --- |
| Subtle | `#E7ECF2` | Internal dividers in dense information, horizontal chart grids, light group boundaries | Main outer frames; use as text |
| Default | `#D6DFE8` | Ordinary information-surface outer frames, structured-region boundaries | Thickening to a 2px decoration |
| Strong | `#BAC6D3` | Major divisions needing strong separation, chart baselines, zero lines | Full-screen use that creates noise |
| Brand tint border | `#B6C9F3` | Boundary of a brand-tinted region only | Stacking with a solid brand fill; use as an ordinary divider |
| Semantic tint border | See `tob-color-and-brand` | Only around the matching semantic tint background | Ordinary neutral borders or decoration |

## Shadows and elevation

The default is flat. A shadow expresses only the hierarchy of "floating above another surface," never importance; importance is expressed first by typography and position. TDesign uses low, medium, and high projection levels for shallow, middle, and top floating layers `[S16]`. E1–E3 below are this baseline's simplified levels after unifying hue, not TDesign's original multi-layer values.

| Level | Value | Objects | Limits |
| --- | --- | --- | --- |
| E0 | No shadow | All in-flow content, tiled information surfaces, canvas | Default; never use E1 as decoration |
| E1 | `0 1px 2px rgba(21,35,52,0.06), 0 1px 3px rgba(21,35,52,0.08)` | A single in-flow surface needing slight lift, with a real background beneath it | At most 2 blocks per viewport; use E1 uniformly at one level |
| E2 | `0 4px 12px rgba(21,35,52,0.10), 0 2px 4px rgba(21,35,52,0.06)` | A local floating layer covering adjacent content without blocking the whole view | Must pair with an opaque white background; never an ordinary panel |
| E3 | `0 12px 32px rgba(21,35,52,0.16), 0 2px 6px rgba(21,35,52,0.08)` | The highest occlusion layer, a global layer that must clearly detach from the page | At most 1 per screen; used with a scrim |

- **Fixed selection order:** background color difference → 1px border → E1 shadow → floating E2/E3. If a white block already reads clearly on a light-gray canvas, use only the surface color difference and add neither border nor shadow.
- Non-floating surfaces do not use an obvious border and a shadow together. A floating layer may use a thin border plus E2/E3, but never an additional colored outline.
- Shadow color is uniformly translucent dark ink blue (`21,35,52`): no pure-black hard shadows, colored glows, inner shadows, long diffuse spread, or opacity above 0.20. Do not skip adjacent levels, and do not place E1 and E3 in nearby areas on the same screen.

## Surfaces and materials

**General rule.** Information surfaces are always opaque solid colors. Surfaces are distinguished by lightness difference, a 1px thin border, or a very light shadow; material serves hierarchy only and never expresses premium decoration. The legal bottom-to-top sequence is Canvas `#F3F5F8` → Surface `#FFFFFF` → elevated Surface → E2/E3 overlay. Within one local area, at most three surfaces may overlap each other.

| Need | Preferred treatment | Allowed strengthening | Prohibited |
| --- | --- | --- | --- |
| Separate page and content | Light-gray Canvas → white information surface | 1px `#D6DFE8` outer border | Thick borders, strong shadows, or a photo background |
| Group same-level information | Direct whitespace: routine 8/12px inside a group (when 16px is used locally, use 32px between groups), 24–32px between groups; gap between groups at least 2× the actual largest adjacent within-group gap | 1px `#E7ECF2` thin line; or a Soft `#F7F9FB` band | Turning every group into a raised white box |
| Lighter secondary ground | Soft `#F7F9FB` or Muted `#EEF2F6`, solid only | 1px Subtle border | Stacking white or semi-transparent surfaces on Soft; low-contrast gray as body text |
| Brand emphasis region | Brand tint `#EAF1FF` + brand light border `#B6C9F3`; text `#163E9E` or `#152334` | At most 1 4px solid brand rule or a small color block | A whole `#2456D6` block as a long-text background; large gradient blocks |
| Elevated surface | E1 + white background, only for content that must detach from its background | 1px border | Adding shadows to every information block by default; grouping by shadow after squeezing spacing |
| Floating layer | Opaque white background + E2 locally or E3 globally + a thin border when needed | A real supporting background at the top or side | Large semi-transparent white areas as data backgrounds; background blur |
| Blocking background | Neutral ink-blue scrim `rgba(21,35,52,0.48)` over everything beneath it, with an E3 white overlay on top | Brand covers may use a lighter local mask | Gradient or colored scrims; using a scrim as an ordinary section background |
| Translucent surface | Floating layers only: white at ≥96% opacity, or plain opaque white | If underlying content must show through, only a small 1–2px visible strip at the edge | Transparent work information surfaces, chart backgrounds, text areas, or canvas |
| Frosted glass | Always prohibited on work pages | A brand cover's non-information area allows at most 1 block: white at 90% + 16px background blur | Use on data, text, or charts; blurring to conceal a low-resolution background |
| Gradients and textures | Only as a brand-cover background; see `tob-color-and-brand` | 2-stop, 135° blue gradient; texture ≤4% | Gradients or textures on work pages, information surfaces, charts, icons, or text |

**Material-conflict judgments.** If two regions are already distinguished by color, border, or spacing, add no material. If background information is noisy, first switch to a solid color or remove the image; do not rescue it with frosted glass. If a floating layer's white background matches what is beneath it, first add a scrim or E2/E3; do not add a colored border. A scrim covers only the layers it occludes, and one viewport keeps only one highest layer; never stack scrims.

## Icons

An icon is an auxiliary symbol, not an illustration. Default to linear icons from one family on a unified grid. Semi's icon tiers of 8/12/16/20/24px and Ant/TDesign's common 16–24px sizes inform the scale `[S4][S12][S17]`. This baseline's work area uses only **12/16/20/24px**; naming and color inherit the hierarchy of adjacent text.

| Size (px) | Use | Rules |
| --- | --- | --- |
| 12 | Secondary symbol beside a 12px auxiliary label or dense legend | Auxiliary only; never the sole carrier of critical meaning and never a replacement for body text |
| 16 | Default: beside inline body text, short labels, or general auxiliary positions | Main tier paired with 14px body text; visual stroke width about 1.25–1.5px |
| 20 | Beside section headings, standalone entry icons, or summary icons needing clearer recognition | Use only 20 within one group; do not mix with 16 |
| 24 | First-level identity, brand covers and topic pages, emphatic graphic anchors | Use sparingly per screen; TDesign's default 16px icons and large 24px icons align with this tier `[S17]` |

- **Linear versus filled.** Default to linear: design 1.5px strokes on a 24px canvas with rounded endpoints and corners and simple joins; optically correct small sizes instead of hard-shrinking a 24px drawing to 12px. Filled versions are only for stronger solid semantic status symbols or emphatic identifiers; icons at the same level within one group must not mix linear and filled. No emoji, bitmap icons, linear-stroke-plus-gradient-fill mashups, or 3D/cartoon icons.
- **Color.** Inherit adjacent text by default: `#4A5D74` or `#152334` beside body text, `#5F7185` for weak auxiliary symbols. Only semantic icons use success/warning/error/info base or deep; only brand-emphasis icons use `#2456D6`. Do not give each icon a different color, and never draw an icon solely in a low-contrast tint.
- **Relationship to text.** When inline, align the icon's visual center to the ink center of the text's first line, not to the container center. A 16px icon beside 14px text uses an 8px gap; a 12px icon beside 12px text uses 6px; a 20–24px icon beside a heading uses 8px. With multi-line text, align only to the first line, not the center of the full paragraph. Never break a line between an icon and its adjacent text.
- **Status and semantics.** For success, warning, error, and information, use at least 2 of these 3 signals: icon shape, corresponding semantic color, and a text label. Do not merely recolor the same shape. Icons must not stand alone as business values, masquerade as interactive symbols, or replace headings.

## Related skills

- `tob-color-and-brand`, `tob-typography-and-layout`, `tob-data-viz-and-density`, and `tob-visual-review` supply color roles, type and layout, data visualization and density, and precedence and review for this baseline.
