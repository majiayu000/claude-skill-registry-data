---
name: carbon-v11-migration
description: "Use when upgrading an existing IBM Carbon v10 product or design to Carbon v11, covering the scope of the official migration guide, design-library and token changes, React and styles-only developer paths, codemod ordering, and post-migration verification."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon v10 to v11 Migration (IBM)

This skill turns the official Carbon migration guide and FAQ read on 2026-12-25 into rules for an agent. It is this library's synthesis, not an IBM publication. It applies only to an existing product or design on Carbon v10 that is moving to v11. It owns the migration sequence and does not replace `carbon-design-foundations`, `carbon-components-and-patterns`, `carbon-content-design`, `carbon-react`, `carbon-web-components`, or `carbon-visual-review` for the target state.

## Scope and status

- **Only v10 to v11.** These instructions are not a fresh v11 installation guide and not a generic design-system migration. For new projects, skip this skill and start with the Carbon foundations and implementation skills.
- **Version status at the source.** The official FAQ states that Carbon v10 assets were deprecated on September 30, 2024 and receive no further updates; `carbon-components` and `carbon-components-react` are deprecated. Assets deprecated from v9 to v10 were removed in v11; assets deprecated in v10 remain through v11 and are intended for removal in v12. Confirm the installed version before acting.
- **No brand redesign is required.** IBM Design Language did not change in v11. Token names, APIs, package layout, and some component behavior did change; those are the migration work.
- **Precedence.** User requirements and accessibility acceptance come first; then the project's installed versions and the official [v11 migration document](https://github.com/carbon-design-system/carbon/blob/main/docs/migration/v11.md); then this summary. The guide and codemods change; recheck the commands before running them.
- **Do not mix v10 and v11 assumptions.** Read the installed lockfile and type declarations. Do not apply v10→v11 codemods to code that is already on v11 or that uses another framework without checking that framework's migration guidance.

## Design migration

- **The Figma libraries are separate.** v11 is a new library with all themes in one file; the v10 library remains frozen on v10. Switching is a manual team migration: swap to the v11 library, then inspect components and styles that did not swap. For text or color styles left behind, the guide describes rebuilding them from the official v11 text or color style files; teams outside IBM use the public v11 Community library for that step. Check nested component text-style overrides too.
- **Token and type changes.** v11 renames tokens around usage, adds layer-set and contextual layer tokens, and removes the light variants that the layer model replaces. Text styles are renamed and consolidated (for example `$body-long-01` → `$body-01`, `$body-short-02` → `$body-compact-02`, `$productive-heading-03` → `$heading-03`, `$expressive-heading-05` → `$fluid-heading-05`). Fixed headings keep the `heading-*` name; responsive headings use `fluid-heading-*`. Designers use the layering tokens; contextual layer tokens are mainly a developer concern.
- **Component changes to review.** v11 adds Actionable Notification and Popover, reworks Tooltip on Popover, turns interactive TooltipDefinition content into Toggletip (disclosure), renames Tabs terminology and adds icon and secondary-label variants, and makes UI Shell themeable. Sizes consolidate around the `xs` through `2xl` scale, whose v11 default is `md` (40px). Keep the target `carbon-components-and-patterns` and `carbon-design-foundations` rules rather than porting v10 quirks.
- Record which v10 library or component still needs a manual design decision instead of assuming the swap finished the migration.

## Developer migration: React

Follow these steps from the official guide in order. Run commands only in the v10 project and review their diffs.

1. **Consolidate the package.** Install `@carbon/react`; it provides React components, styles, and icons. Remove `carbon-components`, `carbon-components-react`, `carbon-icons`, and `@carbon/icons-react`. The guide's import codemod is `npx @carbon/upgrade migrate update-carbon-components-react-import-to-scoped --write`.
2. **Switch to Dart Sass.** Remove `node-sass`, install `sass` through the project's package manager, and make Sass resolve imports from `node_modules`. The old Sass entry `@import 'carbon-components/scss/globals/scss/styles.scss';` becomes `@use '@carbon/react';`. Use `with (...)` for configuration, remove v10 feature flags, and remove the `carbon--` prefix from variables, mixins, and functions. Import only the Sass areas you need when not using the full entry.
3. **Fix component sizes.** Replace the deprecated `small` boolean with `size="sm"`, then normalize size values. Run `npx @carbon/upgrade migrate small-to-size-prop --write` before `npx @carbon/upgrade migrate size-prop-update --write`. These are the names on the current official Develop migration page and in the checked `@carbon/upgrade` 11.47.0 CLI; run `npx @carbon/upgrade migrate --help` for the installed version because other revisions of the migration document have shown plural variants. Reversing the command order can fail. Components affected include Accordion, Button, ComboBox, Dropdown, Select, MultiSelect, DataTable, DatePicker, FileUploader, Link, Modal variants, NumberInput, OverflowMenu, Search, Tag, TextInput, TimePicker, Toggle, and ContentSwitcher.
4. **Move icons.** Import from `@carbon/react/icons` and replace sized imports such as `Add32` or `Add16` with `<Add size={32} />` or `<Add size={16} />`. Run `npx @carbon/upgrade migrate icons-react-size-prop --write`, then `npx @carbon/upgrade migrate update-carbon-icons-react-import-to-carbon-react --write`. Review codemod warnings: icon refs may need `React.forwardRef`, and snapshots may need manual updates. Some icons were removed or renamed (`Delete` → `TrashCan`, `EditFilter` → `FilterEdit`, `BackToTop` → `UpToTop`); consult the guide's replacement table.
5. **Update removed props and changed APIs.** Check the guide's full list of deprecated props, accessibility changes, and `className` placement changes. `className` now reaches the component's outermost element for many components, so inspect selectors that targeted inner nodes. Inline and Toast Notification are now information-only with `role="status"` and optional `log`/`alert`; use Actionable Notification for an action. Tabs are composable: put `contained` on `TabList`, use `TabList`/`TabPanels`/`TabPanel`, use `selectedIndex` on `Tabs`, and let `Tab` children be labels.
6. **Verify the migrated result.** Review the diff, run the project's tests and type checks, then inspect rendered light/dark themes, focus, keyboard behavior, and affected flows under the Carbon visual and Web accessibility skills before calling the migration complete.

## Styles-only, icon, and token-package paths

- **Styles only:** replace `carbon-components` with `@carbon/styles`, install Dart Sass, and switch to `@use '@carbon/styles'` or `@use '@carbon/styles/scss/components/<component>'` with the same `with (...)` configuration changes and `carbon--` cleanup. The v11 default class prefix is `cds`; update selectors or configure `$prefix: 'bx'`. CSS Grid is the default; import `@use '@carbon/styles/scss/grid/flexbox';` only when retaining the old Flexbox grid behavior.
- **Icons and token packages:** `carbon-icons` is deprecated and unsupported. For React, migrate imports to `@carbon/react/icons`; the consolidated `@carbon/react` package replaces `@carbon/icons-react`. The standalone `@carbon/icons-angular`, `@carbon/icons-vue`, `carbon-icons-svelte`, and `@carbon/icons` packages serve their own stacks. Direct users of `@carbon/colors`, `@carbon/elements`, `@carbon/grid`, `@carbon/layout`, `@carbon/motion`, `@carbon/themes`, and `@carbon/type` must upgrade each package and update import names and prefixes; importing through `@carbon/styles` or `@carbon/react` is preferred.
- **Other frameworks:** the guide directs Svelte, Angular, Vue, LWC, and Web Components users to the relevant framework guidance. Web Components is an official Carbon stack in v11: follow the official `@carbon/web-components` migration guidance and `carbon-web-components`. The Angular, Svelte, and Vue packages are community-supported; follow their own instructions and do not assume React codemods apply.

## Verification and completion

- Treat the migration as incomplete until the old package imports, Sass entry, size props, icon names, and removed notification/Tabs assumptions are gone and the app builds and renders in the project's real conditions.
- Run the official codemods with review; they do not claim to fix every custom wrapper, CSS selector, snapshot, or ref. Record unresolved manual items in the change.
- Use `testing-strategy` and `ui-evidence-and-recheck` for validation. Add `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, and `web-tables-and-filters` for acceptance of the migrated interaction states.
- A successful build is not proof of visual parity. Recheck typical pages, modal and notification flows, Tabs, icons, theme switching, and zoom at the supported breakpoints against `carbon-visual-review`.

## Related skills

- `carbon-design-foundations`: the v11 target visual rules and tokens.
- `carbon-components-and-patterns`: the v11 target component and pattern rules.
- `carbon-content-design`: copy affected by migration, including notification wording.
- `carbon-react`: v11 React implementation.
- `carbon-web-components`: v11 Web Components implementation.
- `carbon-getting-started`: current design resources and package selection for new work.
- `carbon-visual-review`: rendered review after migration.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-tables-and-filters`: target accessibility acceptance.
- `testing-strategy`, `ui-evidence-and-recheck`: validation and evidence.

## Sources

Official Carbon pages read on 2026-12-25 (Asia/Shanghai):

- [Migration guide overview](https://www.carbondesignsystem.com/getting-started/migrating/guide/overview), [Design migration](https://www.carbondesignsystem.com/getting-started/migrating/guide/design), [Develop migration](https://www.carbondesignsystem.com/getting-started/migrating/guide/develop), and [Migration FAQs](https://www.carbondesignsystem.com/getting-started/migrating/faqs)
- [Carbon v11 migration document](https://github.com/carbon-design-system/carbon/blob/main/docs/migration/v11.md) and [`@carbon/upgrade`](https://github.com/carbon-design-system/carbon/tree/main/packages/upgrade)

The guide was updated on 2026-09-30. It covers v10 to v11 only; recheck the current migration document and codemod names for the versions actually installed.
