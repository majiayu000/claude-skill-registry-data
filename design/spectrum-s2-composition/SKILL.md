---
name: spectrum-s2-composition
description: "Use when composing or reviewing an app surface that explicitly follows Adobe Spectrum 2, covering app-frame regions and navigation, content areas, containers, spacing and density, international-ready layout, icons, illustrations, and brand assets."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Spectrum 2 Composition and Assets

This skill turns the official Spectrum pages on app frame, containers, spacing, inclusive layout, icons, illustrations, and brand read on 2026-12-18 into rules an agent can apply. It is a library summary, not an Adobe publication. It owns page-level structure and product assets; `spectrum-design-foundations` owns color, typography, token values, and object-style values.

## Scope and precedence

- Use this skill only when the interface has explicitly adopted Adobe Spectrum 2. For React implementation use `react-spectrum-2`; for Web Components use `spectrum-web-components`; for unstyled React behavior use `react-aria-accessibility`.
- This skill owns app-frame zones, header and side-navigation constraints, content-area scrolling, containers, padding, density, product icon and illustration rules, and brand-asset boundaries. It does not own component purpose (`spectrum-component-guidance`) or wording (`spectrum-content-design`).
- Follow the user's product requirements first, then the installed version's official guidance, then this summary. Where the official page is still a draft, empty, or contradictory, say so and do not turn an example into a requirement. Do not invent density presets, mobile navigation widths, or unspecified container rules.
- This skill covers Web layouts. It is not a native-app layout guide, and it does not define data-visualization palettes. Do not label a non-Spectrum layout as Spectrum-conformant from this file.

## App frame

The official browsing-context definition is a frame with a mandatory header, an optional side navigation, and a required flexible content area. The editing-context guidance is still being defined; apply the browsing rules below only where they fit the actual context.

- Use **three zones**: navigation, global actions (view, layout, zoom, assistants), and contextual actions for the selected object or workflow. Keep global and contextual actions in their assigned places rather than mixing every control into one toolbar.
- Include a header in every app-frame layout. Do not repeat the side navigation's top-level destinations in it. The header should offer at most one primary call to action, excluding universal actions such as sign in or sign out.
- Put the skip-to-main link first in keyboard order. Let Tab enter and leave the header, arrow keys move among its items, and Space or Enter select while focus stays on the selected item. Full keyboard acceptance remains with `web-keyboard-focus-and-dialogs`.
- In an editing header, keep the height at the documented **56px**. Do not redesign or recolor the product lockup to make it fit.

## Side navigation

- Use side navigation together with the header; it does not replace the header. Use either icon-only navigation or icons at the first level only; nested levels have no icons.
- The expanded navigation starts at **160px** and should auto-fit the longest label by default so translation does not clip it. Minimum widths by nesting depth are **160px / 200px / 240px** for one / two / three levels. Labels are one or two concise words (at most three) in the source locale and default to two-line truncation.
- The suggested starting point for switching to an overlay navigation on small screens is **768px**; the product chooses its actual breakpoint. On mobile, focus starts on Create and ends on Close; Escape closes the tray.
- Do not put the same navigation destination set in both the header and the side navigation. Use a documented collapse control and keep its accessible name accurate: **"Show menu labels"** when collapsed and **"Hide menu labels"** when expanded.
- Resizing must have a non-drag alternative. Arrow keys adjust a focused resize handle. Name navigation and content regions, use normally one main heading, and let F6 reach the major regions.
- Follow the official blueprints for annotated examples. Blueprints are not component APIs, and their sample labels do not override the product's terminology.

## Content area

- In a single-section layout, let the page scroll as one unit. Do not create several independent scrolling regions that trap the wheel or keyboard focus. Put high-attention, non-scrolling controls where they remain reachable.
- Put long or infinite content below the stable controls. Use a vertical split only when one side can be minimized; do not use a permanent split just to fit more controls.
- At narrow widths, grids should reflow, hide, or combine columns instead of forcing horizontal scrolling on primary content. Keep the primary task above the fold of its layout.
- Use gradients only behind content, never behind the header or navigation. Use Adobe-supplied brand gradients when one is called for, and let only one area carry the high-attention treatment.

## Containers, padding, and spacing

- Group related concepts in a container. A card is one distinct object; a marketing block that presents several concepts is a container, not a card.
- Separate groups with background contrast, shadow, border, or spacing. **Do not combine a border and a fill on the same container.** Generally emphasize one group at a time. A container's hover or dragged shadow should strengthen only when that container is interactive or actually moving.
- Use the documented container padding mapping instead of picking a visually pleasant number:

| Context | Padding token | Web value |
|---|---|---|
| Extra-small cards | `spacing-100` | 8px |
| High-density panels and small cards | `spacing-200` | 12px |
| Medium-density panels and cards | `spacing-300` | 16px |
| Low-density or large cards; mobile standard and alert dialogs | `spacing-400` | 24px |
| Desktop standard and alert dialogs | `spacing-500` | 32px |
| Takeover dialogs | `spacing-600` | 40px |

- Keep layout spacing and component spacing separate. Use the Spectrum layout steps for regions; use the documented component spacing for the base, container, and list-item relationships inside a component. Do not hard-code gaps or shrink targets to close a layout hole.
- **Density is not size.** Compact shifts each applicable spacing token down one step; spacious shifts it up one step; regular is the default. For example, regular `spacing-200` becomes compact `spacing-100` or spacious `spacing-300`.
- Only **collections** (lists, groups, table item gaps) and **containers** (cards and toolbars, vertical and horizontal padding) support this density change. Basic controls such as buttons and text fields do not. Do not apply a spacing-only density setting to every component on the page.

## International-ready layout

- Support the product down to **320px** wide where Web is the target. This is a floor for testing, not a reason to hide the primary task.
- Plan for translated text expansion. The official maxima are 300% for source strings up to 10 characters, 200% for 11 to 20, 180% for 21 to 30, 160% for 31 to 50, 140% for 51 to 70, and 130% above 70. Test with the longest supported translation in the real layout.
- Keep labels outside icon artwork and images. Do not rely on a check mark, an X, a hand gesture, an animal, or a color to communicate a status across cultures. Some symbols and meanings reverse or disappear in another locale.
- Do not mirror everything for right-to-left languages. Mirror only a component whose guidance calls for mirroring and directional icons such as Back. Do not flip clocks, video, check marks, or slash symbols; directional illustrations need dedicated right-to-left artwork.
- Left-align body text for the active direction and never justify it. Keep body lines to at most **80 Latin characters (40 CJK characters)** and aim for the 50-to-75 range. Allow for the taller line height and different glyph metrics of complex scripts.

## Icons and illustrations

- Use the official S2 icon set. S2 interface icons are outline-led and mostly monochrome; reserve filled variants for the few documented cases such as a selected badge. Do not redraw an icon for one platform, invent a new icon by combining two, or recolor a button to make an icon fit.
- Keep the official icon size and implementation rules in `react-spectrum-2` or `spectrum-web-components`. This skill owns the visual role: an icon may clarify or reinforce a label, not replace an accessible name or become decoration in every row.
- Do not create illustrations from scratch, resize them, recolor them, or compose a new one. Spectrum illustrations are supplied in **48x48**, **96x96**, and **160x160** sizes.
- Use the **Linear** illustration style (gray-800, low attention, reusable) for ordinary empty and guidance states. Use the **Gradient** style only for approved product-category moments, at most one in a view; never use it for an error or critical state. Use the illustration guidance in `spectrum-component-guidance` for orientation and message role.

## Brand assets

- Do not invent a logo, illustration, product name treatment, color, or gradient. Use the official product lockup and supplied brand assets; keep their colors intact on dark backgrounds.
- A desktop splash screen is justified only when loading takes more than **2 seconds** or is not instantaneous. Otherwise show the product instead of a brand animation.
- Use brand color for primary file types and neutral colors for secondary file types, as documented. Do not recolor the whole interface with a product hue or turn a Spectrum token into a custom brand palette.
- When a brand request cannot be met with documented assets or tokens, report it as a product or design-system decision. Do not quietly apply an off-system color or shadow.

## Review checklist

- [Synthesis] Does the app frame contain a header, optional side navigation, and one clear flexible content area, with no duplicate top-level navigation?
- Are the header height (editing context), side-navigation widths, labels, collapse control, and responsive overlay checked at the relevant sizes?
- Does the page scroll as one unit, and are gradient or high-attention treatments kept out of the header and navigation?
- Do containers use spacing, fill, border, or shadow with only one separation device, and do their padding and density match the tables above?
- Did the longest translation, 320px width, actual reading direction, and longest line length get checked with real content?
- Are only official illustrations used at approved sizes and styles, with Gradient reserved for a single non-critical, high-attention moment?
- Was any brand or custom-element gap recorded instead of filled with an invented color, size, or illustration?

## Related skills

- `spectrum-design-foundations`: color, typography, states, tokens, object-style values, border widths, radii, and shadows.
- `spectrum-component-guidance`: when to use a component, its message role, and component-level rules.
- `spectrum-content-design`: voice, tone, wording, onboarding copy, and alternative text.
- `react-spectrum-2`: S2 React installation, components, icons, style macro, and Provider.
- `spectrum-web-components`: the framework-agnostic `swc-*` implementation.
- `spectrum-visual-review`: evidence-based review that applies this skill.
- `web-accessibility-and-themes`, `web-responsive-and-input`, `web-keyboard-focus-and-dialogs`: generic accessibility and responsive acceptance.
- `interaction-motion`, `gesture-haptics-and-sound`: motion and touch behavior.

## Sources

Official Spectrum pages consulted on 2026-12-18 (Asia/Shanghai):

- [App frame overview](https://spectrum.adobe.com/foundations/app-frame/overview)
- [Header](https://spectrum.adobe.com/foundations/app-frame/header-browsing-context), [side navigation](https://spectrum.adobe.com/foundations/app-frame/side-navigation-browsing-context), [content area](https://spectrum.adobe.com/foundations/app-frame/content-area-browsing-context), and [blueprints](https://spectrum.adobe.com/foundations/app-frame/creating-bluelines-browsing-context)
- [Containers](https://spectrum.adobe.com/foundations/layout-and-structure/containers)
- [Component spacing](https://spectrum.adobe.com/foundations/layout-and-structure/spacing/component-spacing)
- [Inclusive design](https://spectrum.adobe.com/foundations/inclusivity/inclusive-design)
- [Internationalization](https://spectrum.adobe.com/foundations/inclusivity/internationalization) and [bi-directionality](https://spectrum.adobe.com/foundations/inclusivity/bi-directionality)
- [Icon fundamentals](https://spectrum.adobe.com/foundations/icons-and-illustrations/icon-fundamentals) and [illustration](https://spectrum.adobe.com/foundations/icons-and-illustrations/illustration)
- [Visual language: brand](https://spectrum.adobe.com/foundations/visual-language/brand)

Several app-frame drafts and brand pages are labelled in progress by Adobe. Verify the live page before enforcing a draft rule; do not present this summary as an Adobe certification.
