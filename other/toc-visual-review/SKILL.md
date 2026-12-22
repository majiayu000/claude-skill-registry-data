---
name: toc-visual-review
description: "Provides the light-theme ToC consumer mobile visual rule priority, hard budgets, conflict resolution, concise pre-delivery self-check, and official source caveats; use it when resolving visual tradeoffs or reviewing a delivered page or visual proposal."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Visual Review for ToC Consumer Mobile

Use this review with the substantive rules in `toc-brand-and-color`, `toc-typography-and-layout`, `toc-shapes-surfaces-icons`, and `toc-data-viz-and-density`. This skill owns the priority order, hard budgets, self-check, and source table for the light-theme pure visual system.

## Rule priority

Resolve visual conflicts from highest to lowest. No brand or decorative requirement may make a higher level yield to a lower one.

| Rank | Priority | What to do in a conflict |
|---|---|---|
| P0 | Content legibility and clear hierarchy | Put text on a readable clean ground; decoration, background, and gradient give way. If a mask is needed, add it or replace the image; never shrink body copy or add a black outline to glyphs |
| P1 | Type scale and weight | Establish hierarchy first through size, weight, and line height; color cannot replace type hierarchy. If one scale tier is not enough, reduce same-level content; never breach the 11 pt minimum tier or add a fifth font size |
| P2 | Spacing and grouping | Related items sit closer; distinct groups are at least twice the actual largest spacing inside adjacent groups. If color emphasis breaks grouping, fix spacing before considering color |
| P3 | Color emphasis | Use brand and peach-apricot emphasis only after P1/P2 are satisfied. Remove excess emphasis; add no third accent color; semantic color expresses meaning only |
| P4 | Shape and depth | Radius and shadow only assist hierarchy. If shadow or thick outline dirties the view or competes with text, fall back to E0 and R4 |
| P5 | Decoration and image effects | Add arc rings, grain, gradients, and collage last. If they conflict with any upper level, delete them, move them, or push them behind content |

## Hard budgets and conflicts

- **Per viewport:** one primary visual landing, plus at most one secondary emphasis. The two focuses cannot both be "large, saturated, high-contrast, centered." At most one brand focus; decorative shapes stay in secondary positions.
- **Accent per screen:** at most one primary brand plus one auxiliary accent color. Semantic colors appear only when meaningful; no third decorative high-saturation color. Chart colors follow their own ordered C1-C8 table, with C1 adapting to the brand and the rest under the existing-brand remapping rule in `toc-brand-and-color`; peach-apricot and error red never substitute for one another.
- **Hierarchy and shape budgets:** visible type levels at most five, and at most three per module; radius values at most three; height levels at most two excluding E0; one primary icon style; chart colors from only one ordered palette. When a budget is exceeded, remove decoration first, merge emphasis next, and reduce parallel content last. Never compress body copy below its minimum size.
- **Conflict example, brand gradient:** a brand wants the Hero gradient extended behind body copy. Remove the gradient after the body or end it at a section boundary and return body copy to a flat light ground.
- **Conflict example, four equal promo blocks:** keep one key visual; make the rest secondary image-text or move them off the first screen.
- **Conflict example, long title:** if the only apparent option is shrinking the title, drop one type tier and allow wrapping rather than compressing leading into collisions; if it still does not fit, split primary and secondary content.
- **Conflict example, crowded chart:** remove decoration first and reduce per-point labels while preserving axes and data clear space; never lower axis labels below 11.
- **Visual decision order:** choose the protagonist → type scale and line width → block spacing → primary-color area and small accents → radii/material for support → ornament last. If removing the final decorative layer makes the page collapse, return to P0 and rebuild hierarchy.

## Compact visual self-check

Ask every question before delivering any page or visual proposal. Every answer must be yes.

1. With the Logo covered, is the brand still recognizable from the warm ground, iris purple, rounded shapes, and image tone? Does the first screen have only one primary landing?
2. Are brand solid, peach-apricot emphasis, and semantic-color areas within budget? Is there only one brand plus one accent color, with no third decorative high-saturation color?
3. Do headings, body, and captions use the prescribed type scale, with the smallest Label not below 11 pt/11 sp/11 px? Has body copy been compressed below 13/20 to serve as default body?
4. Does Han-script body copy fit 18-26 characters per line, remain mainly left-aligned, and meet at least 270 pt/px on the 390 reference canvas? Does narrow H5 reflow naturally without shrinking body size or horizontal scrolling? Are headings at most two lines, with numbers and units intact and unwrapped?
5. Does all spacing sit on the base-4 ladder, with vertical gaps preferring multiples of 8? Does one content module use at most 3-4 main gap steps (excluding screen margins, grid gutters, icon optical correction, system components, and section separators)? Is adjacent in-group actual maximum spacing no more than half the inter-group distance? Do outer margins match the current density?
6. Does carrying-surface padding match 16-20 (large surfaces 24) / 24-28 / 28-32 for the chosen density? Are there three or more nested layers or nested rounded shells? Is body width at least 270 on the 390 reference canvas, and on narrow H5 did you reduce nesting before shrinking type to preserve width?
7. Do radii come only from 0/4/8/12/16/24/28/full-circle, stay concentric, and total at most three per viewport? Is E0 still the default, with no pure-black shadow?
8. Do surfaces prefer matte flat fill? Does frosting appear only on photos/strong color? Is there at most one large-area gradient, and none under small type, body copy, or charts?
9. Are images only proportionally cropped, without cutting the subject at eyes, hands, or product marks? Does one image group share color temperature and saturation? Are there unrelated stock images or mixed styles?
10. Do icons share one grid and stroke set, default to line style, center vertically with text, use gaps 4/6/8/10 (12-16 for a 40-48 emblem), and sit closer to their text than to the next group? Are Emoji, gradients, glow, or three mixed styles absent?
11. Do chart categories start in C1 → C8 order, with C1 following the adapted brand, C2-C8 at least 3:1 on white/Canvas/Tint, and "Other" in neutral Ink300? Do semantic colors appear only for meaning, with main markers at least 3:1 against their actual light ground? Does the axis start correctly, grid keep only thin horizontal lines, and tick/legend type sizes and whitespace qualify?
12. Is density consistent across the whole screen and appropriate? Does a Standard page read as a cramped table wall, or an Immersive page as stacked high-saturation blocks?
13. In a conflict, did you preserve content legibility, type hierarchy, and spacing before reducing color and ornament? With all arc rings, grain, and collage removed, is hierarchy still clear?
14. Has the work stayed strictly within pure visual standards, without smuggling in component states, interaction feedback, motion, responsive behavior, full experience-level accessibility/compliance, dark mode, internationalization, copywriting, or implementation?

## Official sources and caveats

The original specification records the access date **2026-12-18 (Asia/Shanghai)**. These are the only official documents it actually read and used to support general principles; attribution markers in the citing ToC skills resolve to this source table:

1. **[S1]** Apple Human Interface Guidelines - Typography: https://developer.apple.com/design/human-interface-guidelines/typography.md
2. **[S2]** Apple Human Interface Guidelines - Color: https://developer.apple.com/design/human-interface-guidelines/color.md
3. **[S3]** Apple Human Interface Guidelines - Charts: https://developer.apple.com/design/human-interface-guidelines/charts.md
4. **[S4]** Apple Human Interface Guidelines - SF Symbols: https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md
5. **[S5]** Android Developers - Content composition and structure: https://developer.android.google.cn/design/ui/mobile/guides/layout-and-content/content-structure?hl=en
6. **[S6]** Android Developers - Material Design 3 in Compose: https://developer.android.google.cn/develop/ui/compose/designsystems/material3?hl=en

- **Provenance caveat:** the specific color values, font combinations, spacing/radius/shadow numbers, icon tiers, categorical palette, and density tiers are independently specified recommendations. They are not official Apple or Google requirements, do not claim to be platform mandates, and do not copy protected assets.
- **Authority boundary:** cited official documents support the attributed general principles only; all other values remain this specification's design advice. The review remains a light-theme pure visual review, not behavioral, accessibility-conformance, implementation, or platform acceptance.

## Related skills

- `toc-brand-and-color`, `toc-typography-and-layout`, `toc-shapes-surfaces-icons`, and `toc-data-viz-and-density` hold the rules being checked. Complete experience work belongs to the owning `web-*` or `app-*` skills; implementation belongs to `code-clarity-and-types`, `error-handling-and-diagnostics`, and `code-change-practices` as applicable.
