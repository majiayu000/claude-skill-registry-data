---
name: tob-visual-review
description: "Use when reviewing or specifying ToB visual design for enterprise PC Web and admin interfaces, covering rule priority, conflict resolution, per-screen limits, the complete pre-delivery self-check, and official-source provenance."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# ToB Visual Review: Precedence, Limits, and Self-Check

## Rule priority

### Fixed precedence

1. **Text readability and hierarchy first.** Preserve minimum font size, line height, line length, and a clear heading–body hierarchy. No color, background pattern, or shadow may make text smaller, thinner, more crowded, or place it over a complex background.
2. **Spacing and grouping order second.** When relationships between objects are unclear, first adjust spacing, alignment, column width, and indentation. If still unclear, only then add a 1px border, and last a shadow or background. Never use color to replace grouping.
3. **Color emphasis third.** Only after the first two are correct, apply color to genuine importance or semantics. Semantic color outranks brand color: when an error or warning appears, the area's semantic red/yellow takes priority and brand blue withdraws from that area.
4. **Surfaces and borders fourth.** Only when hierarchy still cannot be expressed, use background lightness, a 1px border, or E1; use E2/E3 only for floating layers. Do not add boxes first and then look for where information goes.
5. **Icons and decoration last.** Icons obey text alignment and visual weight. Under crowding or conflict, remove illustration, gradient, texture, and decorative lines first. Never add decoration just to look "more like a major brand."

### Conflict decision table

| Conflict | Choose | Avoid |
| --- | --- | --- |
| A heading should be more eye-catching vs. body text needs its full size | Raise heading weight by one level or increase its size one step; or open 8–12px of vertical spacing | Never drop body text to 12px or flatten line height; never combine a colored background + thick border + large shadow at once |
| Two pieces of information both want brand blue | Let only the primary focus use brand blue; give the secondary focus deep-ink weight, size, or a neutral background | A second brand-blue emphasis, or introducing a third accent color for the secondary focus |
| A real warning/error in a data area | Use local semantic colors as defined in `tob-color-and-brand`, retaining an icon and text | Brand-blue decorative borders, a brand-tint background, or gradients |
| Content is very dense vs. wanting rounded, floating boxes | First widen columns or add sections, then enable Compact; keep fills solid and surfaces flat | Shrinking fonts, axis labels, or 12px icons; stacking shadows |
| Parallel information blocks all look like overlays | Give E2/E3 only to the genuinely highest layer over content; ordinary in-flow information surfaces use E0 only | Giving every block E1 |
| A dark solid fill vs. a lot of body copy | Use a solid fill only for short headings, key numbers, and short labels; use white backgrounds and deep-ink text for body copy | Laying long body paragraphs over a large dark or brand-color fill |

## Per-screen limits

- **Non-semantic accent hues ≤2:** brand blue + auxiliary cyan. Semantic colors appear only when their actual meaning exists and do not count as decorative accents. When exceeded, remove the accent or convert it to neutral hierarchy.
- **Primary focus ≤1 per 1440×900 viewport**, formed jointly by at most two of position, font size, font weight, saturation, and background color. **Secondary focus ≤2.** Primary + secondary total ≤3; three equally high-saturation blocks must not compete.
- **Font-size tiers ≤6 per work viewport; font weights ≤3 tiers** (400/500/600), and in practice usually only 2–3 weights appear. **Icon-size tiers ≤3 per screen.**
- **Shadow levels ≤3 (E1–E3), and the same screen usually shows only 1 nonzero shadow level.** Ordinary work viewports have ≤2 fixed content blocks carrying shadows. The highest floating layer per screen contains only 1 E3 group.
- **Radius tiers ≤3 per work viewport** (usually 4, 6, 8). Gradients or 3D are for covers only and at most 1 group per page; a textured area is only 1 small patch and ≤4%.
- **Charts: ≤6 colored series per chart recommended, hard cap always ≤8.** With ≤8 categories use the 1→8 color order; with >8 use only 1→7 and merge the 8th category onward into Other `#6F8296` (see `tob-data-viz-and-density`). On non-chart pages, brand area is ≤10% and must not exceed the budget in `tob-color-and-brand`.

## Visual self-check before delivery

1. **Positioning and boundaries.** The whole is a light, flat, restrained enterprise work interface; no glass, neon, or 3D work content; the output has not drifted into excluded component states, interaction, motion, accessibility, responsive design, dark theme, or code implementation.
2. **Brand and imagery.** Logo is in its original form, clear space ≥50% of its subject height, not stretched, and no lettering is cropped; photos/illustrations/3D use at most one primary image language and do not cover text; gradients appear only on covers and have exactly 2 stops.
3. **Color roles.** Only the four role families brand, auxiliary, semantic, and neutral are used; text is not a long stretch of brand blue; red and green never convey meaning by color alone; brand/auxiliary/semantic areas are respectively 3–8% / ≤3% / 0–4%, and neutral is ≥85%.
4. **Type hierarchy.** At most 1 H1; 4–6 font-size tiers on one screen; body 14/22 (Compact 13/20), labels ≥12px; Chinese has no negative tracking or faux italic; long-form line width is 560–720px, left aligned, with 12/16px paragraph spacing.
5. **Typography details.** Mixed scripts have natural spacing; decimal places are fixed and thousands grouping consistent; amount, percentage, unit, and date formats are consistent; IDs, amounts, and primary metrics are not truncated.
6. **Spacing and grid.** Every gap lies on the 4px scale table (2px is optical only); group gaps are ≥2× the actual largest adjacent within-group gap (16px inside means 32px outside); 12 columns with a 24/16px gutter; page margins 32/24px; ordinary pages contain no filler-like gaps >96px.
7. **Shape and depth.** Radii are only 2/4/6/8/12/fully rounded; ordinary work pages have no 12px large panels; 1px borders use the matching roles; shadows are only E1–E3 and genuinely necessary; no colored shadows, large hard black shadows, or full-screen floating blocks.
8. **Materials.** Default to opaque solid colors; the work area has no gradients, textures, frosted glass, or translucent data surfaces; a scrim only covers lower layers; local surface hierarchy is ≤3.
9. **Icons.** Only 12/16/20/24px; one consistent style per group; 6/8px spacing from text and aligned to the first line's center; color inherited from text or semantic/brand roles; no emoji, gradients, or mixed styles.
10. **Charts.** Assign categorical colors per `tob-data-viz-and-density`: ≤8 categories use the 1→8 order; >8 use only 1→7 and merge the 8th onward into Other `#6F8296`; categorical marks are ≥3:1 on every allowed solid background; each chart always has ≤8 visual color groups, recommended ≤6; the same entity keeps the same color; semantic colors are not misused as categories; horizontal grid is 1px `#E7ECF2`, axes are 1px; ticks/legends are 12/18, line width 2px; no 3D/gradient/shadow; annotations, units, and axis ranges agree.
11. **Density.** The whole page selects only Standard or Compact; Compact is used only for dense comparison regions and its body is ≥13px; no third density and no mixing two spacing systems within one region.
12. **Priority and caps.** Type scale comes before spacing, spacing before color, and color before decoration; non-semantic accents ≤2, primary focus 1, secondary focus ≤2, font-size tiers ≤6, radius tiers ≤3.

## Official sources and provenance

**Official references (consulted vendor material).** The `[S#]` markers throughout the ToB skills point to the vendor documentation or official GitHub repository files below. The source records its access date as **2026-12-18, Asia/Shanghai**, and states that only official documents or official repository source files actually read through `web_search` / `web_fetch` during source compilation are indexed; pages not fully read or yielding only navigation were not used as evidence. These are reference inputs for scale, hierarchy, and trade-offs, not official mandates for this team baseline.

- `[S1]` [Ant Design — Color](https://raw.githubusercontent.com/ant-design/ant-design/master/docs/spec/colors.zh-CN.md)
- `[S2]` [Ant Design — Typography](https://raw.githubusercontent.com/ant-design/ant-design/master/docs/spec/font.zh-CN.md)
- `[S3]` [Ant Design — Layout](https://raw.githubusercontent.com/ant-design/ant-design/master/docs/spec/layout.zh-CN.md)
- `[S4]` [Ant Design — Icons](https://raw.githubusercontent.com/ant-design/ant-design/master/docs/spec/icon.zh-CN.md)
- `[S5]` [Arco Design — Style guideline](https://raw.githubusercontent.com/arco-design/arco-design/main/site/docs_spec/style-guideline.zh-CN.md)
- `[S6]` [IBM Carbon Design System — Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview)
- `[S7]` [IBM Carbon Design System — Typography](https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview)
- `[S8]` [IBM Carbon Design System — Spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview)
- `[S9]` [IBM Carbon Design System — 2x Grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview)
- `[S10]` [Semi Design — Tokens](https://raw.githubusercontent.com/DouyinFE/semi-design/main/content/basic/tokens/index-en-US.md)
- `[S11]` [Semi Design — Typography](https://raw.githubusercontent.com/DouyinFE/semi-design/main/content/basic/typography/index-en-US.md)
- `[S12]` [Semi Design — Icon](https://raw.githubusercontent.com/DouyinFE/semi-design/main/content/basic/icon/index-en-US.md)
- `[S13]` [Fluent 2 — Typography](https://fluent2.microsoft.design/typography/)
- `[S14]` [Fluent 2 — Shapes](https://fluent2.microsoft.design/shapes/)
- `[S15]` [Fluent 2 — Layout](https://fluent2.microsoft.design/layout/)
- `[S16]` [TDesign — Light theme variables](https://raw.githubusercontent.com/Tencent/tdesign-common/main/style/web/theme/_light.less)
- `[S17]` [TDesign — Global size variables](https://raw.githubusercontent.com/Tencent/tdesign-common/main/style/web/_variables.less)

**Team-derived baseline.** Concrete color values, type-scale mappings, the 12-column layout, shadow definitions, and quotas that are not attributed to a specific source are synthesized defaults of this specification, not the original values of any one design system. In particular, the default role palette, E1–E3's hue-unified shadow levels, the categorical and continuous chart palettes and plot dimensions, and the Standard/Compact rules are team baselines rather than official vendor or standards-body mandates. No such baseline should be attributed to a vendor merely because a cited reference informed its underlying convention.

## Related skills

- `tob-color-and-brand`, `tob-typography-and-layout`, `tob-surfaces-and-icons`, and `tob-data-viz-and-density` own the substantive visual rules that this review verifies.
