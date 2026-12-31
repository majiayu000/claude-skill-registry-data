---
name: carbon-react
description: "Use when implementing an IBM Carbon interface in React with @carbon/react, covering package and Sass setup, theme and layer wiring, Grid/Column/Stack layout, icons, component imports, DataTable accessors, Modal handlers, and version-specific verification against installed types."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon React (IBM)

This skill covers the React implementation of IBM Carbon with `@carbon/react`. It is original guidance checked on 2026-12-23 against the published package README and type declarations of `@carbon/react` 1.123.0 (published 2026-12-16) and the official Carbon React setup page. It is not an IBM publication and does not bundle IBM code, fonts, icons, or assets. Design decisions belong to `carbon-design-foundations` and `carbon-components-and-patterns`; this skill owns wiring them in React.

## Scope and version check

- **Applies to explicit Carbon adoption.** Use this skill when a React project has chosen IBM Carbon. For Web Components use `carbon-web-components`; for another framework, follow the current Carbon implementation guide for that stack. This skill covers `@carbon/react` only.
- **Check installed versions first.** Run `npm ls @carbon/react @carbon/styles react react-dom` or inspect the lockfile. The checked release is `@carbon/react` 1.123.0 with `@carbon/styles` 1.122.0. If the project pins another version, read that version's [Storybook](https://react.carbondesignsystem.com/) and local `.d.ts` files instead of assuming every prop described here exists.
- **Existing v10 code is a different job.** If the project uses `carbon-components-react`, `carbon-components`, `node-sass`, old `carbon--` Sass names, or `small` size props, stop and use `carbon-v11-migration` before installing v11 packages. Do not apply v11 guidance to v10 packages as though the upgrade had happened.
- **Keep ownership clear.** `carbon-design-foundations` owns visual tokens and grid rules; `carbon-components-and-patterns` owns component choice and behavior; `carbon-content-design` owns copy; `web-*` skills own complete accessibility acceptance. Do not hide a design or behavior gap behind an undocumented prop or custom CSS.

## Install and include styles

Install the package and Dart Sass in the app's own dependency set. The checked package declares React `^16.8.6 || ^17.0.1 || ^18.2.0 || ^19.0.0`, matching `react-dom`, `react-is` ranges for those major versions, and Sass `^1.33.0` as peer requirements; let the package manager report a mismatch instead of forcing an install.

```bash
npm install @carbon/react sass
```

In the root or global stylesheet, import all Carbon styles or only the components used:

```scss
@use '@carbon/react';

// Or, for a smaller entry:
// @use '@carbon/react/scss/components/button';
```

When running the Dart Sass CLI directly rather than through a bundler, pass `--load-path=node_modules` so the package import resolves.

Import components from `@carbon/react`; import named icons from the `@carbon/react/icons` entry point. The package ships TypeScript declarations, so use the installed types as the API reference.

```tsx
import { Button, Column, Grid, Theme } from '@carbon/react';
import { Add } from '@carbon/react/icons';

export function WorkspaceIntro() {
  return (
    <Theme theme="white">
      <Grid>
        <Column sm={4} md={8} lg={12}>
          <Button kind="primary" renderIcon={Add}>
            Create workspace
          </Button>
        </Column>
      </Grid>
    </Theme>
  );
}
```

This example is illustrative and was type-checked against the checked package in this library's research; it has not been rendered as a complete app. The project still needs its normal application entry point, build pipeline, and runtime checks.

## Theme and layer wiring

- **Page or region theme:** Wrap the region in `Theme` from `@carbon/react`. Its checked `theme` values are `white`, `g10`, `g90`, and `g100`. It applies the Carbon theme and layer context, so components inside use the correct values. Prefer this over hand-writing `cds--g100` or `cds--white` classes.
- **Root:** Wrap the application root once in the product's default `Theme`. If the product offers a mode control, switch the theme value from product state and update the root surface, color-scheme metadata, illustrations, and icons deliberately as described in `carbon-design-foundations`.
- **Inline theming:** Use a nested `Theme` only for a major contrast shift, such as a dark UI Shell inside a light page. Do not nest Gray 10 inside White or Gray 90 inside Gray 100 for decoration. `Theme` accepts a polymorphic `as` prop when the themed region should be a `header`, `main`, `section`, or another element.
- **Nested surfaces:** Use `Layer` from `@carbon/react` for depth inside one theme. In 1.123.0 its `level` is `0`, `1`, or `2`, and `withBackground` applies the layer background. Let `Layer` resolve contextual tokens rather than setting a layer background or border by hand.
- **Both layer mappings can coexist in a product.** Explicit layer-set tokens such as `$field-02` and `$border-strong-02` name one depth; contextual tokens such as `$field` resolve through `Layer`. Carbon explicitly permits the two techniques independently or together. Use explicit sets for a component fixed to one layer or in design specs; use contextual tokens for reusable components that render at several depths. Do not assign a token from a different layer set to simulate depth.

## Layout APIs

The default `@carbon/react` Grid uses CSS Grid. `Grid` takes `condensed`, `narrow`, `fullWidth`, `withRowGap`, and `align`; `Column` takes `sm`, `md`, `lg`, `xlg`, and `max` span settings, each of which can be a number, `true`, a supported percentage, or a `{ span, offset, start, end }` object. Use those breakpoint settings instead of custom media queries and widths when the grid already expresses the layout.

- `sm` maps to the 4-column standard grid, `md` to 8, and `lg`, `xlg`, and `max` to 16. A value such as `lg={12}` spans 12 of 16 columns at Large and above unless overridden at a larger breakpoint.
- `condensed` uses Carbon's 1px gutter, `narrow` hangs the container 16px into the gutter, `fullWidth` removes the default max width, and `withRowGap` adds a row gap matching the gutter.
- A `Grid` nested inside a parent `Grid` becomes a subgrid. Keep the subgrid inside a `Column` so it inherits the right track definition and responsive span; put responsive column props on that wrapping column.
- `Stack` lays out children with a consistent gap. Its `orientation` is `horizontal` or `vertical`; `gap` is a number selecting a spacing step on Carbon's scale or a custom CSS length string. Use `Stack` to own gaps instead of adding external margins to every child.
- `Layer` and `Theme` are layout context, not replacements for semantic structure. Choose `as` or HTML landmarks so headings, lists, forms, and navigation keep their meaning.

## Component import and state anchors

Use the real component from `@carbon/react`; do not copy its rendered DOM or restyle generated `.cds--*` classes. Where a component already owns state and semantics, pass its documented props and handlers rather than rebuilding its internals.

| Need | Checked API anchors in 1.123.0 |
|---|---|
| Action | `Button` exports `kind`, `size`, `renderIcon`, `hasIconOnly`, and `iconDescription`. `ButtonSet` is the group wrapper. Use Carbon's kinds from `carbon-components-and-patterns`; do not invent a new emphasis kind. |
| Text field | `TextInput` requires `id` and `labelText`, and accepts `helperText`, `invalid`, `invalidText`, `warn`, `warnText`, `value`, `defaultValue`, and `onChange`. Use `TextArea` for long multi-line input. |
| Selection | `Dropdown` requires `id`, `titleText`, `label`, and `items`, and reports `onChange({ selectedItem })`; `MultiSelect`, `ComboBox`, and the native `Select` are separate families. Pick by user need in `carbon-components-and-patterns`, not by visual similarity. |
| Notification | Exports include `InlineNotification`, `ToastNotification`, `ActionableNotification`, and `Callout`. They take Carbon props such as `kind`, `title`, `subtitle`, and close handlers; do not display error/status feedback with custom divs. |
| Dialog | `Modal` takes `open`, `modalHeading`, `primaryButtonText`, `secondaryButtonText`, `onRequestSubmit`, and `onRequestClose`; `danger` and `passiveModal` select the documented variants and `size` accepts `xs`, `sm`, `md`, or `lg`. Keep open state in the caller and respect Carbon's request callbacks. |
| Table | `DataTable` is a compound, render-prop family. Use the supplied accessor functions (`getTableProps`, `getHeaderProps`, `getRowProps`, `getCellProps`, `getSelectionProps`, `getToolbarProps`, `getBatchActionProps`, and related accessors) to pass state and semantics to Carbon's table elements. Check the installed declarations before destructuring a render object. |
| Loading | Use `InlineLoading`, `DataTableSkeleton`, and the Carbon loading/progress components rather than a custom spinner. Their size, label, and status props are version-specific. |

- **Icons:** Import the specific icon from `@carbon/react/icons`; do not copy SVG path data or install a second icon family. Use `renderIcon={Add}` for a visual icon slot. When a button is icon-only, supply the component's required accessible label/description instead of relying on the icon name to be announced.
- **Modals:** Render one modal state at a time and follow the user-initiated, single-task rules in `carbon-components-and-patterns`. Pass `launcherButtonRef` when needed so focus returns to the invoking control; never replace Carbon's focus trap with a custom one. Keyboard and focus behavior remain accepted under `web-keyboard-focus-and-dialogs`.
- **Tabs:** The current package exports the structured `Tabs`, `TabList`, `TabPanels`, and `TabPanel` family alongside vertical and icon-tab variants. Use the matching installed API and let Carbon manage selection and keyboard behavior; do not pair the old single-component assumptions with the new compound components without checking the installed docs.
- **AI and charts:** Carbon for AI styling, the AI label, and AI-enabled components follow `carbon-for-ai`; charts and dashboards follow `carbon-data-visualization`. Use the Carbon/AI and Carbon Charts packages with their installed types rather than treating those features as part of the core component API or inventing props.

## Styling and extension rules

- Prefer a Carbon prop, component variant, or available token over a new wrapper. Style custom content from the Design Language/Carbon tokens; do not paste hex values, font sizes, or spacing numbers from the docs into CSS.
- Theme and layer changes belong through `Theme` and `Layer`. Color overrides for one component should not reach into another component's internal class names.
- If Carbon genuinely lacks a pattern, build the smallest local composition from existing components and tokens, then verify its states and accessibility. Do not fork a Carbon component or use a global selector to change all `.cds--btn` or `.cds--field` elements.
- Keep custom acceptance in the rendered product: check default, focus, error, disabled, loading, dark/light theme, and zoom states as applicable. Add `testing-strategy`, `ui-evidence-and-recheck`, and `web-accessibility-and-themes` to the change rather than treating a successful build as visual proof.

## Operational and version notes

- **Telemetry:** The checked `@carbon/react` 1.123.0 README states that the package uses IBM Telemetry to collect de-identified and anonymized metrics and that installing it agrees to telemetry collection; it links an opt-out page. Review this against the project's privacy policy before shipping, and use the documented opt-out if required. Do not add undocumented globals to suppress it.
- **Do not assume API stability from prose:** `@carbon/react` exports changed across major versions. In particular, use the installed declarations and Storybook for Modal, Tabs, DataTable, and Fluid components. `@carbon/react` 1.123.0 supports React 16.8.6 through 19 by peer ranges, but verify the app's renderer and framework integration.
- **License:** The package metadata inspected reports Apache-2.0 for `@carbon/react`, `@carbon/styles`, `@carbon/motion`, and `@carbon/web-components` on 2026-12-23. Dependency and font licenses still apply when distributing a built app; inspect the dependency notices rather than assuming one license covers every bundled asset.

## Related skills

- `carbon-design-foundations`: tokens, grid and breakpoint rules, themes, layers, and type styles.
- `carbon-components-and-patterns`: selection, placement, state contracts, and pattern choice.
- `carbon-content-design`: all visible copy and accessible naming as content.
- `carbon-web-components`: the equivalent implementation path with `@carbon/web-components`.
- `carbon-data-visualization`: Carbon chart and dashboard rules.
- `carbon-for-ai`: AI label, AI styling, and AI-enabled components.
- `carbon-v11-migration`: upgrading an existing Carbon v10 React project.
- `carbon-getting-started`: design resources, supported stacks, and contribution routes.
- `carbon-mcp`: official Carbon MCP lookup when it is connected; never a substitute for installed types.
- `carbon-visual-review`: review and acceptance procedure for the rendered result.
- `ibm-design-language`: IBM brand layer and non-product visual expression.
- `code-clarity-and-types`, `error-handling-and-diagnostics`, `testing-strategy`, `ui-evidence-and-recheck`: implementation, error handling, tests, and UI evidence.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-tables-and-filters`, `web-responsive-and-input`: Web behavior and accessibility acceptance.

## Sources

- [Carbon: Carbon Core - React](https://carbondesignsystem.com/getting-started/developing/carbon-core/react), accessed 2026-12-23; describes `@carbon/react` package contents, install, style imports, and icon entry point.
- [Carbon: 2x Grid code](https://carbondesignsystem.com/building-blocks/foundations/2x-grid/code), [Color guidelines](https://carbondesignsystem.com/building-blocks/foundations/color/guidelines), and [Themes](https://carbondesignsystem.com/building-blocks/foundations/themes/overview), accessed 2026-12-23 for Theme, Layer, and Grid context.
- `@carbon/react` 1.123.0 tarball from the npm registry, published 2026-12-16 and inspected 2026-12-23: package README, `es/index.d.ts`, `es/components/Grid/GridTypes.d.ts`, `es/components/Grid/Column.d.ts`, `es/components/Theme/index.d.ts`, `es/components/Layer/index.d.ts`, `es/components/Stack/Stack.d.ts`, `es/components/Button/Button.d.ts`, `es/components/TextInput/TextInput.d.ts`, `es/components/Dropdown/Dropdown.d.ts`, `es/components/Notification/Notification.d.ts`, `es/components/Modal/Modal.d.ts`, `es/components/DataTable/DataTable.d.ts`, and `es/components/Tabs/Tabs.d.ts`. Package metadata from `npm view @carbon/react@1.123.0`, `npm view @carbon/styles@1.122.0`, and `npm view @carbon/web-components@2.70.0` on 2026-12-23.
- [Carbon React Storybook](https://react.carbondesignsystem.com/) for the installed-version component examples and API controls.

This skill records a point-in-time API check, not a guarantee that every prop is stable. Re-run the version check and the relevant type/build/rendered checks in the product.
