---
name: spectrum-web-components
description: "Use when building or reviewing Adobe Spectrum 2 interfaces with the framework-agnostic @adobe/spectrum-wc package and its swc-* custom elements, including setup, theming, component selection, and pre-release limits."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Spectrum Web Components Gen 2

## Scope and versions

- This skill covers **Spectrum Web Components Gen 2**, distributed as one package, `@adobe/spectrum-wc`, whose elements use the `swc-*` prefix. The official index snapshot of 2026-12-18 says it is in active development and listed **2.0.0-beta.8** on npm. Treat it as pre-release: verify the installed version, inspect that version's own API reference, and do not promise stable APIs or complete parity with React Spectrum 2.
- Gen 1 is a different architecture under different package names and `sp-*` tags. Do not mix Gen 1 and Gen 2 setup, theming, or examples. The official site links a dedicated Gen 1 versus Gen 2 guide and migration guide; use those for a migration decision rather than translating tags by hand.
- This skill covers setup and the Gen 2 component inventory. Use `spectrum-design-foundations` for visual values, `spectrum-component-guidance` for component purpose and content behavior, `spectrum-content-design` for writing, and `react-spectrum-2` when the project uses React. Adobe's component guidance describes design intent; it does not prove that an equivalent Gen 2 component is implemented. Check the current Gen 2 index.
- Treat the official Gen 2 per-component references and `llms-full.txt` as the primary API sources. This file is an entry map, not a substitute for those references.

## Setup

The official quick start was read on 2026-12-18:

```bash
yarn add @adobe/spectrum-wc
```

An equivalent package-manager install is fine. Then:

```ts
// Once at the app entry: global styles and design tokens.
import '@adobe/spectrum-wc/swc.css';

// Where the element is used: this import registers the custom element.
import '@adobe/spectrum-wc/components/button/swc-button.js';
```

```html
<html class="swc-theme swc-theme--light">
  <body>
    <swc-button variant="accent">Save</swc-button>
  </body>
</html>
```

- The package is one unit but components are **subpath imports**. Import each component's `.js` entry where it is used so bundlers include only what is needed. The `.js` import is the normal registering import; import the class module directly only for extension or typing.
- Apply `swc-theme` plus `swc-theme--light`, `swc-theme--dark`, or `swc-theme--adaptive` on an ancestor such as `<html>` or the app root, not separately on each component. Gen 2 uses theme classes, not Gen 1's `<sp-theme>` wrapper.
- The snapshot did not verify a framework-specific bundler setup, SSR behavior, or every bundler. For those, follow the installed package and official getting-started/customization guides; do not copy React Spectrum 2's bundler requirements into a Web Components project.
- Do not add a framework wrapper just to install this package. Web Components work as custom elements in plain HTML and framework templates, provided the framework's property/event binding rules are respected. For framework-specific binding, consult that framework's documentation rather than this Adobe guide.

## Component map

The Gen 2 index snapshot lists about 50 `swc-*` entries. Grouping below is editorial; names and existence can change before release. The index also links pattern guidance and an all-in-one `llms-full.txt` with component APIs.

- **Buttons and actions:** `swc-button`, `swc-action-button`, `swc-action-group`, `swc-button-group`, `swc-close-button`, `swc-infield-button`, `swc-ai-button`, `swc-suggestion-item`.
- **Forms and choices:** `swc-text-field`, `swc-radio-group`, `swc-radio`, `swc-dropzone`, `swc-upload-attachment`.
- **Color:** `swc-color-handle`, `swc-color-loupe`.
- **Navigation and disclosure:** `swc-accordion`, `swc-accordion-item`, `swc-tabs`, `swc-tab`, `swc-tab-panel`, `swc-divider`.
- **Menus and overlays:** `swc-menu`, `swc-menu-item`, `swc-menu-separator`, `swc-popover`, `swc-tooltip`.
- **Display and feedback:** `swc-asset`, `swc-avatar`, `swc-badge`, `swc-card`, `swc-icon`, `swc-ui-icon`, `swc-illustrated-message`, `swc-meter`, `swc-progress-bar`, `swc-progress-circle`, `swc-status-light`, `swc-thumbnail`.
- **AI and conversation entries:** `swc-ai-button`, `swc-conversation-thread`, `swc-conversation-turn`, `swc-message-feedback`, `swc-message-sources`, `swc-pixel-loader`, `swc-prompt-field`, `swc-response-status`, `swc-response-status-step`, `swc-suggestion-group`, `swc-suggestion-item`, `swc-system-message`, `swc-thread-alert`, `swc-user-message`.
- Many AI entries are described by the index as pattern-exploration pieces. Do not present them as production-ready, fully accessible, or design-complete without checking their individual official reference and the installed version. `swc-ai-button` and `swc-suggestion-item` appear in the action grouping by role as well as in the AI family.

## Design and accessibility boundaries

- Start from the task and the Spectrum component guidance, not from whichever element is convenient. `spectrum-component-guidance` explains roles such as action emphasis, choice semantics, alert carriers, content collections, and AI actions. Map those roles only to components actually present in the installed SWC version.
- SWC elements handle their own internal roles, state, and keyboard interaction, but consumers still supply required accessible names, labels, descriptions, and component-specific attributes. Read each component reference's accessibility section before use. For example, an icon-only control still needs an accessible name, and a visual status dot still needs its text.
- Some primitives have restrictive interaction contracts. `swc-infield-button` is documented as pointer-only and not in the tab order, so never use it as the sole mouse/keyboard route to a required action. `swc-meter` exposes its meter role inside the shadow tree, not on the host, so do not add a duplicate role to the host. In general, inspect the render tree and accessibility tree instead of guessing where roles live.
- Generic Web behavior still belongs to the `web-*` skills: keyboard and dialogs in `web-keyboard-focus-and-dialogs`, forms in `web-forms-and-recovery`, accessibility and themes in `web-accessibility-and-themes`, responsive input in `web-responsive-and-input`, and review evidence in `web-review-and-handoff`.
- For visual customization, use the official customization pages for theme/scale, fonts, global element styling, component styles, and scoped registries. APIs differ by component; check CSS custom properties, parts, slots, and events in that component's installed reference. Do not assume a React Spectrum 2 prop or style-macro name is a Web Components attribute.
- The index itself says to read the accessibility section of each component before use. Offline checks and axe-core are useful but are not proof of real screen-reader or keyboard usability; follow `web-accessibility-and-themes` and `testing-strategy` for real interaction checks.

## Review checklist

- Confirm the project chose SWC Gen 2, is not mixing Gen 1 `sp-*`, and knows the installed pre-release version.
- Confirm global CSS and theme classes are applied once high in the tree and every used element is imported through its `.js` subpath.
- Confirm each chosen element exists in the installed version and its own official reference supports the needed slots, events, and required accessibility attributes.
- Report design-only or index-only guidance as an implementation gap, not as an available component.
- Hand visual values to `spectrum-design-foundations`, layout/composition to `spectrum-s2-composition`, writing to `spectrum-content-design`, and complete interaction evidence to the `web-*` and testing skills.

## Related skills

- `react-spectrum-2` and `react-aria-accessibility`: the React implementation route and shared accessibility guidance.
- `spectrum-design-foundations`, `spectrum-s2-composition`, `spectrum-component-guidance`, and `spectrum-content-design`: Adobe design decisions shared across implementations.
- `spectrum-visual-review`, `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-responsive-and-input`, and `web-review-and-handoff`: review and complete Web behavior.
- `testing-strategy` and `ui-evidence-and-recheck`: verification and evidence rules.

## Sources

- Official SWC Gen 2 index: <https://spectrum-web-components.adobe.com/llms.txt> (the Gen 2 index read on 2026-12-18), all-for-one API reference: <https://spectrum-web-components.adobe.com/llms-full.txt>, and docs: <https://spectrum-web-components.adobe.com>.
- Official package: <https://www.npmjs.com/package/@adobe/spectrum-wc> and repository: <https://github.com/adobe/spectrum-web-components>.
- Official Gen 1 index for comparison only: <https://opensource.adobe.com/spectrum-web-components/llms.txt>.
- Official "Build with AI" page: <https://spectrum-web-components.adobe.com/build-with-ai> was checked on 2026-12-18. It offered the `npx skills add https://spectrum-web-components.adobe.com` command and listed two downloadable Agent Skills: Gen1 and Migrate from Gen1 to Gen2. It did not list a dedicated Gen 2 build skill, so this file does not send readers to an unverified skill download URL. The setup snippets come from the Gen 2 documentation snapshot read that day.
