---
name: ui-icons
description: Makes interface icons look clean and professional — thin, consistent outline icons (Lucide-style) that share their label's color and weight, instead of chunky filled, two-tone or hand-drawn glyphs. Use this skill whenever you build or edit any UI or technical diagram that contains icons, such as sidebars, nav menus, tab bars, toolbars, buttons, dashboards, settings pages, tables, or SVG architecture diagrams.
license: MIT
metadata:
  source: "https://github.com/GabrielBigardi/ui-icons-skill"
  icon-library: "https://github.com/lucide-icons/lucide"
---

# UI Icons

Icons in an interface or diagram are supporting cast. The label carries the meaning; the icon makes the item faster to scan and find. Icons that do this well look like the ones in the sidebars of Linear, Stripe, Vercel, Apple, or GitHub: thin open outlines, all from one family, in the same color as the text beside them. Icons that fail are filled, chunky, two-tone glyphs that are louder than their labels and blur into similar-looking blobs at small sizes.

## The target look

Outline (stroke) icons with no fills, all from one icon family (Lucide by default). Rendered at 16–20px with a stroke that looks about as thick as the stems of the label's letters. Colored with `currentColor` (or matching the exact neutral/accent ink of the adjacent label) so they match their label in every state. Plenty of open space inside each glyph so the shape still reads at small sizes. When an item is selected, the row's color and background change; the icon's style does not.

## Step 1: Use an icon library, never hand-drawn paths

Do not write SVG path data from memory. Freehand paths produce wobbly curves, off-grid points, mismatched corner radii, and uneven weights. Pull official SVG paths from **Lucide** (`lucide-icons/lucide`, ISC License).

- **One library per product.** Never mix icon libraries in one document or application.
- **Use current, canonical Lucide 1.x names** (`house`, `chart-column`, `circle-question-mark`, `trash`, `ellipsis`). Verify names against `lucide-icons/lucide` rather than guessing.
- **Keep local verified copies** under `docs/assets/icons/` when embedding into standalone SVG architecture diagrams so diagrams render offline without external dependencies.

## Step 2: Pick the expected metaphor

Pick conventional metaphors so each icon can be recognized from its label. Every item in one list or diagram layer gets a distinct icon. Never force icons where a plain text label is already clear.

Refer to `references/icon-mapping.md` for verified Lucide icon names across navigation, developer tools, infrastructure, files, actions, and status indicators.

## Step 3: Size, stroke, and alignment

| Context | Label size | Icon size | strokeWidth (24-unit viewBox) |
|---|---|---|---|
| Dense tables, diagram nodes, inline badges | 12–13px | 14–16px | 1.75–2 |
| Sidebar and nav items, buttons, menus, tabs | 14–15px | 18–20px | 1.75 |
| Page or section headers | 16–20px | 20–24px | 1.5 |

- Keep one consistent size for every icon inside a given list or diagram level.
- Align icon and label vertically on the same baseline/center with clean horizontal spacing (6–10px).

## Step 4: Color and states

- Use `stroke="currentColor"` (or exact label ink `#1D1D1F` / `#6E6E73` / `#FFFFFF` / `#0071E3` in standalone SVGs).
- Icon color matches its label color, or sits one step lighter in the same neutral family. Never a competing hue.
- No colored rounded-square tiles behind icons, no gradients, no drop shadows, no two-tone fills, no emoji standing in for icons.

## Checklist before finishing

- All icons come from Lucide (outline variant), pulled from official SVG files, never hand-drawn.
- Icons within each list or diagram tier share one size and matching stroke weight.
- Icons match their label color and sit quieter than the label.
- No fills, two-tone, emoji, colored tiles, gradients, or shadows on icons.
