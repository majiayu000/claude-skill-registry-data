---
name: tob-color-and-brand
description: "Use when designing or reviewing the light-only ToB visual baseline for enterprise PC Web, admin, analytics, operations, and SaaS interfaces, covering scope and handoffs, visual principles, brand and imagery, color roles and revised values, pairing, area budgets, and accent limits."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# ToB Color and Brand: Light Visual Baseline

## Scope, handoff, and use

This is the light-only visual baseline for enterprise PC Web, admin consoles, business analytics, operations workbenches, CRM, finance, supply-chain and R&D management systems, SaaS administration, and enterprise dashboards. Its purpose is a consistent, implementable interface derived from visual rules alone.

- **Inputs:** page goal, user roles and core tasks, product type, existing brand assets, target viewport, and established experience constraints.
- **Outputs:** a light visual direction or visual-review opinion covering color roles, type scale, spacing, shape, surfaces, icons, charts, density, conflict resolution, and visual self-check results.
- **Visual-decision handoff:** full Web and admin experience, including behavior, themes, and acceptance, belongs to the relevant `web-*` skills. This skill supplies its light visual decisions and the visual acceptance basis; a page has only one visual-decision source. For token ownership and the export handoff, follow [Visual role and token handoff](../../../../README.md#visual-role-and-token-handoff); this skill defines visual roles and values only and does not produce CSS variables or token files.
- **Behavior handoff:** Component behavior and complete Web experience belong to the relevant `web-*` skills: `web-task-flows-and-states`, `web-tables-and-filters`, `web-forms-and-recovery`, `web-keyboard-focus-and-dialogs`, `web-accessibility-and-themes`, `web-responsive-and-input`, `web-permissions-and-trust`, and `web-review-and-handoff`. Dark and high-contrast fallback belongs to `app-visual-roles-and-icons`. Implementation belongs to `code-clarity-and-types`, `error-handling-and-diagnostics`, and `code-change-practices`. When invited only to review visual design, do not change behavior or implementation.

**When to use.** Use this baseline to design from scratch or review the light visual scheme of an enterprise PC Web product. **Default use:** unless a brand change is explicitly requested, apply it as written. With an existing brand, replace the brand roles and derive and retest pairings as described under existing-brand adaptation; keep neutrals, fonts, type scale, spacing, grid, radii, shadows, chart color order (with the brand slot adapting to the new brand), and density unchanged so the page does not lose coherence.

**Out of scope.** This skill defines only light-theme visual decisions and the baseline contrast needed to accept them. It explicitly excludes all component behavior specifications and states: interaction, sizing, variants, and behavior for buttons, inputs, forms, validation, radio buttons, checkboxes, switches, selects, tables, lists, top navigation, side navigation, tabs, breadcrumbs, bottom tabs, modals, drawers, notifications, toasts, cards, filters, pagination, tags, badges, avatars, progress, and empty/error/loading state pages. It also excludes hover/pressed/focus/disabled feedback; animation and motion; complete experience-level accessibility and contrast compliance, keyboard use, screen readers, and ARIA; responsive breakpoints and multi-device adaptation; dark mode; internationalization; copywriting; font licensing; code, CSS variables, component APIs, framework or component-library selection, and design-token JSON. The color values and contrast floors stated here remain visual inputs to `web-accessibility-and-themes` and the acceptance checks in `web-review-and-handoff`.

**Evidence basis.** Official sources are used only to check scale, hierarchy, and trade-offs. The `[S#]` markers in this skill resolve in the official-source table owned by `tob-visual-review`. Concrete color values, type mappings, grids, shadows, and quotas not attributed to a specific source are synthesized defaults of this team baseline, not the original values of any single design system.

## Visual position and principles

**Position.** A calm, reliable, precise, restrained enterprise work interface: a light-gray canvas, white information surfaces, deep ink-blue-gray body text, and brand blue as a low-to-medium-area accent; medium radii, low-contrast thin borders, and short, soft shadows. It follows Carbon's use of neutral-gray layers to organize content areas and TDesign's use of a small number of color levels and light shadows to establish order `[S6][S16]`.

1. **Information before decoration.** Type size, weight, alignment, and distance establish hierarchy first; color, borders, and shadows intervene only when hierarchy remains unclear. No gradient, illustration, or texture may compete with data, headings, or body text.
2. **Neutrals carry structure; color carries meaning.** At least 80% of a work viewport consists of white, light gray, ink, and thin borders. Brand, auxiliary, and status colors mark only objects that genuinely need emphasis or distinction. Avoid "rainbow dashboards."
3. **One primary action focus per screen.** Heading hierarchy, area, saturation, and shadow together form at most one primary focus; other emphases step down to neutral weight or a light fill. Do not simultaneously enlarge, embolden, recolor, fill, and shadow something "to be safe."
4. **Group with spacing, not frames.** Within a group, use 8/12px, with at most 16px locally; between groups, 24–32px; between sections, 40–48px. The group gap must be at least 2× the actual largest adjacent within-group gap, so 16px inside requires 32px outside. If 8px, 12px, 16px, and whitespace solve a relationship without changing color, add no border or shadow.
5. **Lightweight, flat, limited depth.** Default to no decorative material; radii center on 4–8px, and shadows belong only to floating layers. No neon, glassmorphism, skeuomorphic highlights, large-area texture, or glow shadows.
6. **Design at 1440×900 and extend across 1280–1920px desktop widths.** Use 1440px as the default composition baseline, with 8px as the main rhythm and 4px as the base unit `[S3][S8]`. Define no breakpoints and do not shrink a mobile layout into a desktop one.

## Brand and imagery

The default brand palette is `#2456D6` (primary), `#163E9E` (deep), `#EAF1FF` (light tint), with `#087C8B` cyan as the auxiliary identity color. Brand presence should be infrequent and consistent.

| Item | Rules and values | Appropriate use | Prohibited |
| --- | --- | --- | --- |
| Brand identity | Primary `#2456D6`, deep `#163E9E`, tint `#EAF1FF`; auxiliary identity color cyan `#087C8B`. Appear sparingly and consistently. | Covers, logos, key numbers, or primary emphasis blocks | Filling working pages with brand blue; using success green or error red as brand decoration |
| Logo | Official original colors or monochrome original form; preserve aspect ratio. Digital UI logo height ≥24px; covers ≥32px. Clear space on all sides ≥50% of the mark's own height. Multi-partner marks share a visual height of 24–28px and default to neutral `#4A5D74`. | Page identity, covers, partner displays | Stretching, cropping, adding shadow/stroke/gradient, rotating, changing semantic color, using a logo as a background pattern |
| Photography | Real work scenes, equipment, or people; natural light, low saturation, cool-gray shadows, and a small amount of brand-blue same-hue objects. Clear subject and blurred or simple background. One image set keeps consistent color temperature and contrast. | Covers, business introductions, case/report hero images | Handshakes, exaggerated posing, heavy filters, text covering the subject, mixing realistic and cartoon styles on one page |
| Image cropping | Banners preferably 16:9 or 21:9; content images 3:2 or 4:3; square 1:1. Recrop from the original; never stretch. Keep subject/focus within a center safe area inset by 15%. | Square images, product images, hero images | Cutting off people's eyes, hands, or key product lettering; subject at the edge; cropping key information from a text screenshot; stretching to fill |
| Illustration | Restrained flat or semi-linear vector style: 1.5–2px lines, rounded endpoints; only brand blue, auxiliary cyan, 1–2 neutrals, and at most 1 warm, small-area accent. | Onboarding, help explanations, brand introductions, covers | Meme-like exaggerated characters, colored noise, heavy gradient painting, large illustrations inside dense data, multiple illustration styles on one page |
| 3D | Only for brand covers, annual reports, or topic hero images; matte geometry, soft studio light, blue/cyan and light-gray materials, at most 1 subject group. | External report covers, brand topics | Transparent glass, chrome, neon, gamified scenes, or everyday admin work interfaces |
| Background | Work pages use solid color only: canvas `#F3F5F8` or information surface `#FFFFFF`. | All everyday work interfaces | Photos, texture, ribbons, light spots, or stars as page backgrounds |
| Gradient | Brand covers only: 135° linear, exactly 2 stops. Default `#2456D6 → #163E9E`; for another brand use the adapted base → deep and retain no default blue. A gradient area carries no body text or charts. | Covers, topic hero images, report title pages | Gradient text, icons, or data marks; dense information on colorful backgrounds; multi-stop rainbow gradients |
| Texture | Only very faint fine dots or a fine grid on covers, opacity ≤4%, never over text areas. | Brand-cover corner decoration | Paper, cloth, noise, brushed metal, or emboss texture on work pages |
| Decorative graphics | At most 1 group per screen, made of 1.5–2px thin lines or geometric color blocks; brand and auxiliary colors only, opacity 8–12%; placed at edges or in upper-right whitespace. | Covers, introductory banners, brand-header whitespace | Shapes resembling data marks, stacking over text, colored confetti, strong patterns above 12% |

**Image budget.** In an ordinary work viewport, photos, illustrations, and 3D combined cover no more than 15% of the area; covers may use 30–45%. Choose only 1 primary image language per screen from solid color, photo, flat illustration, or 3D; gradient and texture are auxiliary only.

## Color system

Assign color by role, not preference. A hue family has four levels: base for emphasis/fill, deep for text or dark fill, tint for a light background, and border for a light edge. This follows mainstream systems' tonal palettes and functional-color division `[S1][S5][S10]`. The table below is this specification's team-derived default baseline.

### Brand, auxiliary, and semantic roles

| Role | Base | Deep | Tint | Border | Use | Prohibited |
| --- | --- | --- | --- | --- | --- | --- |
| Brand | `#2456D6` | `#163E9E` | `#EAF1FF` | `#B6C9F3` | Brand identity, primary emphasis blocks, primary chart series 1 | Large areas of base as ordinary text; use as a status color; exceeding quota |
| Secondary | `#087C8B` | `#075A63` | `#E4F5F6` | `#A8D7DB` | Second emphasis, supporting graphics, chart series 2 | Competing equally with brand blue; replacing a primary meaning color |
| Success | `#12805C` | `#0C6045` | `#E7F6EF` | `#A4D9C4` | Success, completion, positive, achieved | Decoration or ordinary dividers; distinguishing from error by color alone |
| Warning | `#B45F06` | `#884504` | `#FFF4DE` | `#F0CE89` | Risk, pending confirmation, threshold approaching, attention | Using as brand yellow or promotional color; use without warning meaning |
| Error | `#C43D47` | `#942C34` | `#FCECEE` | `#F0B4B9` | Failure, blocking, destructive outcome | Routine emphasis, growth, decoration, or ordinary negative values |
| Info | `#2456D6` | `#163E9E` | `#EAF1FF` | `#B6C9F3` | Objective tips, explanations, informational notices | Using the brand color as Info when the brand is not blue; use without informational meaning |

Info reuses brand blue by default. If the brand is non-blue, Info switches to `#1768C4` / `#0F4B92` / `#E9F3FE` / `#AAD0EF`. Info and brand may share a color value but have different meanings: use Info semantics only when actually conveying an informational explanation.

### Existing-brand adaptation and remapping

- **Inputs and derivation.** Only an authorized primary brand color is required. Existing official deep/tint/border values may be accepted as candidates; if absent, derive them from the primary by adjusting lightness and saturation within the same hue until the contrast floors below are met. Record all four adopted role values and their sources. Do not treat default blue as the new brand's official value, and do not replace only one highlight while leaving blue tints, borders, or gradients behind.
- **Roles that do not change with the brand.** Neutrals/surfaces, fonts and type scale, spacing and grid, radii, shadows, materials, icon style, and density stay as specified. The meanings and pairing rules of Success/Warning/Error/Info do not change. A brand must not wear semantic colors. If the new brand resembles success, warning, error, or auxiliary cyan, the semantic/status area keeps its color and the brand retreats to neutral or a light tint there; the auxiliary role either moves to a color distinguishable from the brand and semantic areas or is reduced to a single emphasis. Do not add a third competing hue merely to retain auxiliary cyan. Chart category 1 follows the adapted brand primary; the remaining categories stay fixed by default. Only when the brand is hard to distinguish from a category color does the visual owner remap just the affected categories and record the new order, never borrowing a semantic color to fill the gap.
- **Retest pairings.** Recalculate on white, Canvas, tint, and actual chart backgrounds. When brand base carries white text, normal-size text needs ≥4.5:1 and large text ≥3:1. A lighter brand fill that misses these floors may carry only dark Ink and must also pass; otherwise it is decoration only, is reduced to small dark text, or is replaced by a deeper solid brand fill for white text. Deep used as small text on white or tint needs ≥4.5:1. Base used for control boundaries, icons, or chart marks needs ≥3:1 against the actual background; if it fails, use deep or drop that use. tint/border are backgrounds and borders only; do not inherit default light-tint lightness merely because the primary is bright.

### Neutral and surface roles

| Neutral/surface role | Value | Use | Prohibited |
| --- | --- | --- | --- |
| Text Primary | `#152334` | Main titles, key body text, key numbers | Pure black `#000000`; other dark colors stacked on top |
| Text Secondary | `#4A5D74` | Secondary body text, icons, legend text, axis titles | Large backgrounds or weak hints |
| Text Tertiary | `#5F7185` | Time, units, footnotes, supporting notes, axis ticks | Below 12px; main explanatory body; information users need to see first |
| Text on Dark | `#FFFFFF`; secondary `#D7E0EC` | Short titles and labels on solid brand or deep-ink fills | White text on tints, light borders, or light chart tiles |
| Border Strong | `#BAC6D3` | Emphasized section boundaries, chart baselines, zero lines | As text color or large fill |
| Border Default | `#D6DFE8` | Ordinary container outer borders | Body text; dense grids |
| Border Subtle | `#E7ECF2` | Internal dividers, horizontal chart grids | Key emphasis boundaries |
| Surface | `#FFFFFF` | Information surfaces, chart backgrounds, floating-layer backgrounds | Making work-data areas semi-transparent |
| Canvas | `#F3F5F8` | Page canvas | A pure-white page that erases information-surface boundaries; covering photos |
| Soft | `#F7F9FB` | Lightweight grouping backgrounds, inset areas | Stacking more than 2 near-white layers |
| Muted | `#EEF2F6` | Neutral stripes, static grouping backgrounds, structural bars | Carrying core information; chart data marks |

### Pairing and use rules

- **Neutrals and text.** `#152334` may sit on `#FFFFFF`, `#F3F5F8`, `#F7F9FB`, and `#EAF1FF`. `#4A5D74` may sit on `#FFFFFF` and `#F3F5F8`. `#5F7185` may sit on the three solid backgrounds `#FFFFFF`, `#F3F5F8`, and `#F7F9FB` (5.015:1 on white, 4.592:1 on Canvas, 4.752:1 on Soft) and is for auxiliary text only, never main explanation or key information. Long body paragraphs must use `#152334`, not a brand color.
- **Brand and auxiliary.** `#2456D6` and `#087C8B` on `#FFFFFF` are only for short headings, numbers, graphics, or brief emphasis. On tint, use the same hue family's deep or `#152334`, never base small text. Solid brand/auxiliary fills may pair with white text; once a solid fill is used, stack no second accent color in that area.
- **Semantic colors.** For text, prefer deep on `#FFFFFF` or the matching tint. Base is for graphic marks, short bold numbers, or short labels, not long text. The warning background is `#FFF4DE`; do not fill entire blocks red, yellow, or green. Semantic colors appear only when the matching fact exists; ordinary categories must not wear semantic colors.
- **Borders and fills.** Borders come only from the border series in the role tables. tint is always a background, never a text color. Light values such as `#EA...` and `#E7...` are not primary body text. Do not use gray to express success, failure, or warning.
- **Sturdiest pairing.** White background + deep-ink text + blue/cyan emphasis + neutral thin borders. Any new color must first prove it belongs to a role in the tables; otherwise do not introduce it.

### Area budgets and accent caps

Estimate the following against the visible area of a 1440×900 work viewport. These are visual proportions, not a pixel-level hard audit; chart data marks follow `tob-data-viz-and-density`.

| Component | Target range | Explanation |
| --- | --- | --- |
| White/light-gray neutral backgrounds and neutral text | ≥85% | Pages, information surfaces, and dividers are predominantly neutral |
| Saturated brand color surfaces or saturated emphasis | 3–8%; at most 10% on an ordinary work page | Primary emphasis, brand bands, primary chart series; above the cap, switch to tint or shrink |
| Auxiliary color | ≤3% | Second-level support only; never competes with the brand for primary focus |
| Semantic colors | 0–4%; 0 when no matching fact exists | Warning/error must not become large fills |
| Cover or topic exception | Brand color may occupy 25–35% | Covers and report title pages only; never an everyday work page |

There are at most **2 non-semantic accent hues per screen**: brand blue and auxiliary cyan. Semantic colors appear only for actual success, warning, error, or information facts. More than two non-semantic hues is ornamental. Area, hue, and focus count constrain one another: when saturated brand area is large, reduce other accents; when brand appears as a small spark, do not add a second high-saturation block.

## Related skills

- `tob-typography-and-layout`, `tob-surfaces-and-icons`, `tob-data-viz-and-density`, and `tob-visual-review` complete this ToB baseline for typography and layout, surfaces and icons, data visualization and density, and precedence and review.
