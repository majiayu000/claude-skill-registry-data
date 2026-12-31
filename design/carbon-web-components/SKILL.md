---
name: carbon-web-components
description: "Use when implementing an IBM Carbon interface with @carbon/web-components, covering package and Sass setup, custom-element registration, cds-* usage, attributes and cds-* events, slots, theming and Layer, and installed-version checks."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon Web Components (IBM)

This skill covers the Web Components implementation of IBM Carbon with `@carbon/web-components`, the framework-agnostic official stack. It is original guidance checked on 2026-12-25 against the published `@carbon/web-components` 2.70.0 package README, metadata, and docs, the official Carbon Web Components getting-started page, and the package's Storybook documentation. It is not an IBM publication and does not bundle IBM code, fonts, icons, or assets. Design decisions belong to `carbon-design-foundations` and `carbon-components-and-patterns`; this skill owns wiring them in the Web Components stack. Use `carbon-react` for React.

## Scope and version check

- **Applies to explicit Carbon adoption.** Use this skill when a project has chosen IBM Carbon and implements it with `@carbon/web-components` custom elements. React projects normally use `@carbon/react` and `carbon-react`. The official developing overview names React and Web Components as the two officially supported stacks; other frameworks are community-supported.
- **Check installed versions first.** Run `npm ls @carbon/web-components @carbon/styles @carbon/icons` or inspect the lockfile. The checked release is `@carbon/web-components` 2.70.0, published 2026-12-16. If the project pins another version, read that version's Storybook, package README, and installed type declarations instead of assuming an example here exists.
- **Keep ownership clear.** `carbon-design-foundations` owns tokens and grid rules; `carbon-components-and-patterns` owns component choice and behavior; `carbon-content-design` owns copy; `web-*` owns complete accessibility acceptance. Do not hide a design or behavior gap behind an undocumented attribute or custom CSS.

## Install, styles, and icons

Install the package with an ESM-capable bundler. The official getting-started page uses Vite and separately installs `@carbon/styles` and `@carbon/icons`.

```bash
npm install @carbon/web-components @carbon/styles @carbon/icons sass
```

In a global stylesheet, import all Carbon styles or only the component you use. Dart Sass is required.

```scss
@use '@carbon/styles';

// Or only one component:
// @use '@carbon/styles/scss/components/button';
```

- `@carbon/web-components` 2.70.0 depends on `lit` 3.1, `@carbon/styles` 1.122.0, and `@carbon/icons` 11.94.0. It declares no peer dependencies.
- The official getting-started page lists `@carbon/icons` for icons and the `cds-icon` element for using them. Use the official icon library and the installed declarations rather than copying SVG path data.
- When running Sass from the command line, make `node_modules` resolvable as a Sass load path. The official styles package documents Dart Sass and the `@use` API.
- For CDN delivery, the official guide exposes per-component scripts by a pinned version or the `latest` tag. Pin the version and hide `:not(:defined)` elements until the element is loaded.

## Register and use elements

In v2, importing a component module registers its custom element as a side effect. The package's current registration guidance recommends the barrel import for every Carbon element you render; it is the default pattern that remains compatible with the planned v3 registration change.

```js
import '@carbon/web-components/es/components/button/index.js';
```

```html
<cds-button kind="primary">Save changes</cds-button>
```

- A per-component barrel registers the related elements in that family (for example button, button set, and skeleton). `import '@carbon/web-components/es';` registers the full library; prefer the per-component barrels unless the app needs every component.
- The README documents a coming v3 change in which importing a class file will no longer self-register its element. Importing the barrel for every element you render is the documented path that works with both v2 and v3. Do not depend on class-file side effects in new code.
- Custom registration is available through `defineCustomElement(CDSButton, { name, registry })` from `es/globals/register.js`; `static is` is supported. The `es-custom` / `cds-custom-*` build, `carbonElement`, and the WCA manifest are deprecated.
- Elements use the `cds-*` prefix and export `CDS*` classes. Declared properties are camelCase in JavaScript and kebab-case as HTML attributes (`helperText` ↔ `helper-text`). Plain HTML attributes pass strings; assign typed or object values through JavaScript properties.
- Events are custom `cds-*` DOM events. Carbon components commonly pair a cancellable `cds-<name>-being...` event with a past-tense event after the action, for example `cds-dropdown-beingselected` and `cds-dropdown-selected`. Use `addEventListener`; do not pass React-style callback props.
- Content is passed as light-DOM children through default or named slots. Style what the component exposes through CSS custom properties, documented CSS parts, or the component's Lit `static styles` extension. Shadow DOM blocks ordinary application CSS from reaching internals, so do not assume a global selector reaches inside a `cds-*` element.

## Theme and Layer wiring

- There is no consumer `<cds-theme>` element or theme-class API in the inspected package. The official guide sets a theme by emitting Carbon theme tokens from an ancestor with Sass:

```scss
@use '@carbon/styles/scss/reset';
@use '@carbon/styles/scss/theme';
@use '@carbon/styles/scss/themes';

footer {
  @include theme.theme(themes.$g100);
}
```

- The guide warns that Button, Notification, Tag, and Content Switcher also need their theme-specific component-token sets through `theme.add-component-tokens(...)`. Add the required sets when writing a theme context; do not rely on the theme alone.
- For depth inside one theme, import the Layer component with `import '@carbon/web-components/es/components/layer/index.js'` and use `<cds-layer>` around the nested surface. It accepts `level` 0, 1, or 2 and `with-background`; nested layers increase the layer context automatically. Layer changes depth tokens, not light/dark theme. Follow the theme and token rules in `carbon-design-foundations` and do not reach into private Storybook attributes for theming.

## Component coverage and API caution

- The package carries Carbon's core families as `cds-*` elements: actions, forms and selection, dialogs and notifications, data tables, navigation, loading, tags, tiles, layout primitives, UI Shell, and more. Confirm that the family exists in the installed version before using it; this guide does not assert component-by-component prop parity with `@carbon/react`.
- The official getting-started page names Angular and Ember, and the package README names Angular and Vue, as examples of frameworks that work with custom elements. No React adapter or detailed framework guide was verified in this research; test the chosen framework integration rather than assuming parity.
- Documentation can lag the package. The getting-started page and README examples in the checked release use a `trigger-content` attribute for Dropdown, while the 2.70.0 Dropdown definition exposes `label` and `title-text` and no `triggerContent` property. Read the installed `.d.ts` files and Storybook stories for the pinned version before copying an example.
- Record the installed version and any docs-versus-types conflict in the change. Do not add a wrapper to work around a prop that exists under another name.

## Styling, operational, and licence notes

- Prefer a Carbon attribute or variant, then a documented CSS custom property or exposed part. Do not clone component DOM or override generated internals with deep selectors. Custom styles should derive from Carbon tokens, not pasted hex or spacing numbers.
- **Telemetry:** the package README states that the package uses IBM Telemetry to collect de-identified, anonymized metrics and that installing it agrees to telemetry collection. Its manifest runs an IBM Telemetry postinstall. Review this against the project's privacy policy, use the documented opt-out when required, and do not add undocumented globals to suppress it.
- **License:** the checked package metadata reports Apache-2.0. Check the dependency and font licences before shipping a bundled application; one licence does not cover every bundled asset.
- **Verification:** run the project's own build, type checks where used, and rendered checks in light, dark, focus, and disabled states. Add `testing-strategy` and `ui-evidence-and-recheck`; a successful import is not proof that the rendered element matches Carbon.

## Related skills

- `carbon-design-foundations`: tokens, grid and breakpoint rules, themes, layers, and type styles.
- `carbon-components-and-patterns`: component choice, placement, and state contracts.
- `carbon-content-design`: visible copy and accessible naming.
- `carbon-react`: the equivalent implementation path for React.
- `carbon-v11-migration`: upgrading an existing Carbon v10 project to v11.
- `carbon-visual-review`: review and acceptance procedure for the rendered result.
- `code-clarity-and-types`, `error-handling-and-diagnostics`, `testing-strategy`, `ui-evidence-and-recheck`: implementation, error handling, tests, and UI evidence.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-tables-and-filters`, `web-responsive-and-input`: Web behavior and accessibility acceptance.

## Sources

Official Carbon sources read on 2026-12-25 (Asia/Shanghai):

- [Carbon: Carbon Core - Web Components](https://www.carbondesignsystem.com/getting-started/developing/carbon-core/web-components)
- [Carbon Web Components Storybook](https://web-components.carbondesignsystem.com/)
- `@carbon/web-components` 2.70.0 package metadata and README, registry metadata at [registry.npmjs.org/@carbon/web-components/2.70.0](https://registry.npmjs.org/@carbon/web-components/2.70.0), published 2026-12-16 and inspected 2026-12-25
- [Web Components registration guide](https://github.com/carbon-design-system/carbon/blob/472442bb88ab79334bf413b51665615cb06d44bd/packages/web-components/.storybook/registration/register.mdx), [styling guide](https://github.com/carbon-design-system/carbon/blob/472442bb88ab79334bf413b51665615cb06d44bd/packages/web-components/docs/styling.md), and [v3 migration guide](https://github.com/carbon-design-system/carbon/blob/472442bb88ab79334bf413b51665615cb06d44bd/docs/guides/cwc-v3-migration.md)

This skill records a point-in-time API check, not a guarantee that every prop is stable. Recheck the installed package, Storybook, and official guides before using an attribute or event from this summary.
