---
name: react-spectrum-2
description: "Use when implementing or reviewing a React Web interface with Adobe React Spectrum 2 (@react-spectrum/s2), covering supported builds, Provider and routing, component families and state contracts, forms and validation, style macro tokens, icons, testing utilities, migration, and the separate AI package."
metadata:
  author: "devcui"
  version: "1.1.0"
---

# React Spectrum 2 Implementation

React Spectrum 2 is Adobe's styled React component library. Its components use React Aria for accessible behavior and the Spectrum 2 visual language. This skill is the implementation handoff for a surface that has explicitly chosen Spectrum: visual intent comes from `spectrum-design-foundations`, and behavior that is not already supplied by S2 belongs to `react-aria-accessibility` and the relevant `web-*` skills.

## Scope and source of truth

- Use this skill when the project imports `@react-spectrum/s2` or the user explicitly asks for React Spectrum 2. For a project that uses React Aria without S2 styling, use `react-aria-accessibility` instead. Do not apply this skill to a generic React app that has not adopted Spectrum. The product AI interface package `@react-spectrum/ai` is separate from `@react-spectrum/s2`; do not assume its components are exported from S2.
- Use the installed S2 version's components, tokens, and props. The APIs summarized here were read on 2026-12-18 and can change. If a prop, token, or setup step is not confirmed in the installed version's docs, inspect the current official documentation instead of guessing.
- The study snapshot was `@react-spectrum/s2` 1.9.0 (2026-12-02), `@react-spectrum/ai` 0.6.0, and React Aria 3.54.0 / React Aria Components 1.23.0. These are version observations, not requirements to pin those versions. Use the installed version and its release notes.
- Do not combine S2 with `tob-*` or `toc-*` visual values. S2 is also not a skin to place on top of another component library's markup; replace the competing control implementation rather than layering S2 styles over it.
- When S2 is used with another version of React Spectrum, the official getting-started guide requires the S2 Provider to be the innermost provider.

## Install and build setup

- Install `@react-spectrum/s2` with the project's package manager and follow the documentation tab for the actual bundler. The guide covers Parcel, webpack, Vite, Next.js, React Router framework mode, Rollup, and ESBuild.
- The styling macro runs at build time. Do not work around a missing macro setup by copying generated CSS or importing package internals. Follow the plugin ordering in the official guide: it must run before the framework React plugin for Vite, Rollup, and ESBuild.
- Next.js app router: the macro uses webpack, and the current guide states Turbopack is not supported. On Next.js 16 or later, start the app with `--webpack`. Create the shared macro instance once and reuse it for server and client builds as the guide shows.
- A full-page S2 app should load the page stylesheet so the background and color scheme exist before JavaScript runs. Importing `page.css` applies the default `base` background to `<html>`; the official guide also documents setting `data-background` and `data-color-scheme` on `<html>` for customization.
- The default bundle includes localized strings for 30+ languages. The getting-started guide shows how to restrict those locales with `@react-aria/optimize-locales-plugin` or its Parcel equivalent. Follow its `locales` list; do not assume that the optimizer is required for correctness.
- Treat the build and CSS extraction configuration as one setup. The guide's bundler examples include extracting atomic CSS and grouping S2 CSS into a shared bundle; preserve those requirements when adapting a project's config.

## Provider, theme, background, and routing

- Render S2's `Provider` at the root as the getting-started guide specifies. It sets locale, page background, and color scheme, loads Spectrum fonts, and connects client-side navigation when a router is supplied. The getting-started guide's page stylesheet supplies the default background; an omitted Provider background is transparent, not an automatic base surface. If you override `background`, use a documented `data-background`/surface role rather than an arbitrary color.
- For server-rendered or framework-mode apps, follow the guide's `elementType="html"` layout pattern, take the language from a server request or loader, and give the same locale to server and client. Do not hard-code one locale for the app.
- Set the background using official provider or page options; do not paint an unrelated background color behind S2 components. Choose the correct surface token role as described in `spectrum-design-foundations`.
- When using S2's own router integration, pass the documented `navigate` function and optional `useHref` where the installed router needs it, rather than wrapping links with custom click handlers. Do not add router options when the app does not use S2's router integration; follow the guide's type augmentation for custom router types. For Next.js and other framework routing, follow the guide's framework tab instead of copying the React Router example.
- Honor the user's color-scheme preference and the documented forced-colors behavior. Theme switching belongs to S2's color-scheme handling and tokens; do not fork every component with a manual dark-mode class. Official docs document light/dark color schemes and tokens, **not a public token-override API for a custom theme**. If a brand requires non-Spectrum theming, treat it as a separate design decision and verify what is supported; do not claim a custom theme recipe exists.

## Component choice and composition

- Start with the S2 component that matches the interaction. Do not rebuild a picker, combobox, menu, dialog, table, list, or tabs from generic `div` elements when S2 already supplies it.
- Use S2's public props and variants for state, selection, validation, density, and styling. Do not target its generated classes, copy internal styles, or reach into private files; those are not supported APIs.
- When S2 lacks the visual treatment you need, first compose documented S2 components or use the style macro on your own layout element. For an entirely custom interactive control, use React Aria behavior with the allowed styling layer as described below; do not copy S2 behavior into hand-written key handlers.
- Use the built-in accessible labels, descriptions, and error slots. An icon-only action still needs an accessible name. If a control already comes from S2, do not add a second keyboard or focus-trap layer on top of it.
- For collections, use the documented data and selection props rather than rendering custom rows that imitate a table. Detailed keyboard, selection, and screen-reader requirements stay with `web-tables-and-filters`, `web-keyboard-focus-and-dialogs`, and `react-aria-accessibility`.

## Component families and contracts

This map summarizes the public 1.9.0 families. The design-site roles and the exact code props are both owned elsewhere: use `spectrum-component-guidance` for which role fits and the installed docs for prop signatures.

| Need | Use these S2 components | Distinction and contract |
|---|---|---|
| Actions | Button, ActionButton, ButtonGroup, ActionButtonGroup, ToggleButton, ToggleButtonGroup, ActionMenu, Menu, Link, LinkButton, ActionBar | Button performs an action; Link/LinkButton navigates. Use `onPress`, not raw mouse-only click wiring. ActionBar shows bulk actions for a selection. Check the docs for action-group and split-button changes. |
| Collections and data | Card, CardView, ListView, TableView, TreeView, TagGroup | Card is one selectable or navigable object; CardView presents a collection of visual/gallery cards; ListView is for interactive lists; TableView is for two-dimensional data with sorting, resizing, editable cells, and expandable rows; TreeView is for nested information. They are not interchangeable visual skins. |
| Navigation and disclosure | Breadcrumbs, Tabs, SideNav/SideNavPanel, Accordion, Disclosure, Menu | Tabs switch related views, SideNav navigates routes/links with selection state (not Tabs), Accordion/Disclosure reveal content. Tabs collapse to a Picker on overflow. Unselected panels unmount by default; `shouldForceMount` keeps them mounted, and forced-mounted inactive panels remain inert. Use the installed component for the navigation contract. |
| Text, choice, and number | TextField, TextArea, SearchField, Checkbox/CheckboxGroup, RadioGroup, Switch, Picker, ComboBox, SelectBoxGroup, SegmentedControl, NumberField, Slider, RangeSlider, SliderInput | Picker is non-editable and can be single or multiple (`selectionMode="multiple"` uses an array value). ComboBox is editable and filtered single choice. SliderInput is the v1.9 editable input pairing for Slider/RangeSlider; NumberField is for numeric entry. Use CheckboxGroup for partial selection, not radio buttons or switches. |
| Dates and times | Calendar, RangeCalendar, DateField, TimeField, DatePicker, DateRangePicker | Use `@internationalized/date` values (not native Date or raw strings). DatePicker composes one field and calendar; DateRangePicker has two fields and RangeCalendar. Date fields submit ISO 8601 strings; preserve the input calendar system even when displaying in a locale calendar. Verify granularity, timeZone, hourCycle, unavailable dates, and range commit behavior in the installed docs. |
| Color | ColorArea, ColorSlider, ColorWheel, ColorField, ColorSwatch, ColorSwatchPicker | There is no single public ColorPicker in S2 1.9.0: compose a picker from these documented primitives. `onChange` fires continuously while dragging; use `onChangeEnd` for commit-like work. |
| Overlays and help | Dialog, AlertDialog, Popover, Menu, ContextualHelp, Tooltip, ToastContainer | AlertDialog for critical acknowledgement, standard Dialog for dismissible information, fullscreen/takeover/custom patterns as documented. ContextualHelp is adjacent help; Tooltip cannot replace it. Toast uses a root `ToastContainer` plus an imperative queue; the minimum auto-dismiss is **5 seconds**, actionable toasts never auto-dismiss, timers pause on hover/focus, and dismissal goes through the queue. |
| Feedback and display | InlineAlert, Meter, ProgressBar, ProgressCircle, Skeleton, Badge, StatusLight, IllustratedMessage, Avatar, AvatarGroup, Divider, Image, LabeledValue | Meter is a read-only value in a range; ProgressBar/Circle show task progress. StatusLight always needs text. Do not use a semantically colored Badge or StatusLight as decoration. |
| AI product UI | Separate `@react-spectrum/ai` | PromptField, PromptTokenField, prompt toolbar/submit/voice controls, token/insert/command/attachment menus, attachments and previews, Chat, Thread and items, UserMessage, ResponseStatus, MessageSuggestionList, MessageFeedback, MessageSource, alerts, PixelLoader, AIButton, Lightbox. This is product UI, not software-engineering guidance; install and use its own package docs. |

## Selection, data, and interaction contracts

- **Collections** accept static JSX or `items` plus a render function. Dynamic rows need stable ids; pass `dependencies` when a row reads changing data instead of remounting the whole collection. Use `loadingState`/`onLoadMore` and the supported async iterator helpers where supplied. Array `.map` output with React keys is a separate valid pattern; a missing key or item identity is a bug.
- **Selection:** use `selectedKeys`/`defaultSelectedKeys`, including the documented `"all"` value for bulk selection over a collection that may still load. Selection callbacks return the updated Set (or `"all"` where documented), not only a row id. Rows may distinguish selection from activation: with no selection interactions, clicked rows invoke `onAction`; once selection exists, click toggles selection and Space selects. Do not add a parallel selection state.
- **Picker and ComboBox are not key-based selection lists.** Picker uses value/defaultValue and can be multiple; ComboBox is single-choice with both input text and a selected key. If you control both text and key, update both from the right callbacks; calling both setters on every event can conflict. Blur normally reverts typed text to the selected item; `allowsCustomValue` allows a new value. Keep visible errors under the field.
- **Drag and drop:** DropZone is the public drop target; pair it with FileTrigger for file selection and use the documented `useDragAndDrop` hooks and drop data for reordering. Reorder within a parent is different from moving across or within tree parents; drop positions can be on, before, after, or root. Native file drops use accepted native drag types. Provide a keyboard/alternative path (upload or paste) instead of claiming pointer drag is accessible. `keyboardNavigationBehavior="tab"` lets embedded widgets use arrow keys; rows with nested controls may need a drag handle.
- **SideNav** uses the documented selected route, real links, and router integration. **Tabs** collapse to a Picker on overflow; unselected panels unmount by default, and only `shouldForceMount` retains them (with inactive panels inert). **TreeView/TableView/CardView** expose built-in loading, empty, selection, or row-action affordances; use them rather than overlaying custom handlers.
- **Forms and validation:** labels must be visible unless a documented exception applies. `validationBehavior` defaults to native blocking; `aria` exposes invalid/required state for assistive technology but does not block submit by itself. Validate on blur/commit/submit, not every keystroke; live validation needs controlled error/invalid state. Pass server errors through Form-level `validationErrors`, clear them after a successful retry, and let Form focus the first invalid field per docs. React 19 can use actions/FormData; React 18 uses `onSubmit`. Use the installed docs for custom validate functions and field-level overrides.
- **Reusing Spectrum's own controls:** do not wrap an S2 menu, popover, field, or table in another independent React Aria state provider or focus scope. Use React Aria directly only for a custom control S2 does not supply. Shared internal composition follows the installed docs.

## Styling and tokens

- Prefer S2's component props and variants. Use the exported `style()` macro for custom layout and tokens, and pass only the properties the S2 `styles` prop explicitly supports; the official guide limits it to layout, spacing, sizing, and positioning properties such as margins, width, flex and grid placement, `alignSelf`, `justifySelf`, `order`, `position`, insets, and `visibility`.
- Do not use the `styles` prop on S2 components for colors, backgrounds, borders, fonts, radii, or shadows. Those must come from component variants, documented token props, or a custom component using the style macro.
- Inside the style macro, prefer semantic names. Colors include the gray and hue scales, accent/informative/negative/positive/notice roles, transparent colors, overlay colors, and text roles. Spacing uses the Spectrum layout tokens; radii, shadows, border widths, and typography uses their own named token sets. Exact token names belong to the installed package; never replace one with a guessed hex or pixel value.
- The macro emits atomic CSS. Do not add a parallel CSS file that restyles S2, and do not import global component selectors such as `.spectrum-Button`. A small reset, if one is genuinely needed, should be in a CSS layer beneath S2; the official styling guide documents this.
- Use static style values wherever possible. Conditions can be nested for breakpoint and state variants. The named breakpoints at research time were `sm` 640px, `md` 768px, `lg` 1024px, `xl` 1280px, and `2xl` 1536px, plus `touch` and `forcedColors`. Use the installed design system's names rather than adding extra breakpoints with raw media queries.
- Runtime conditions can be functions of the component's state (`isHovered`, `isSelected`, `allowsRemoving`, and similar documented values). When a conditional object matches more than one group, the last matching group wins. Keep the conditional map readable instead of duplicating whole components for each state.
- For focus, call the macro's `focusRing()` helper only where the component can provide `isFocusVisible`; passing a plain `:focus` style would show a ring on pointer clicks. Never remove the ring to get a cleaner look. Detailed keyboard-focus requirements are owned by `web-keyboard-focus-and-dialogs`.
- Use the macro's scaling helpers instead of raw pixels when size must respond to input mode or text settings. The guide includes `size()` (pixel value converted to the correct scale for touch or non-touch), `space()` (rem-based spacing), and `fontRelative()` (font-relative sizing using a 14px root by default). Use a token whenever one exists.
- The macro can define typed CSS custom properties for reusable values. Use them for local composition values, not to override S2's built-in component tokens. The style macro's `css()` escape hatch exists for exceptional custom styling, but official docs discourage resets and overriding component internals. If a design calls for a runtime color that has no Spectrum token, treat it as a design gap and a product decision rather than generating an off-palette color in application code; that priority is this library's guardrail, not a claim that the API forbids it.

## Icons

- Import icons from `@react-spectrum/s2/icons/<Name>` and style them with the documented icon style helper. Do not copy SVGs from the docs website or mix several icon packs on one surface.
- Use the approved icon sizes: XS 14px, S 16px, M 18px, L 20px, and XL 22px. Use the icon color role that matches its text or action; do not choose a new hex value. Icons inherit the text color in many components, so check the rendered state.
- A custom icon is a 20x20 SVG with `viewBox="0 0 20 20"` and `fill="var(--iconPrimary, #222)"`. Use the official icon builder or transformer when adapting an existing SVG rather than altering a Spectrum icon by hand.
- Icons that convey meaning need an accessible name or accompanying text; decorative icons must not add noise for screen readers. Keep icon direction and mirroring consistent with the language and interaction direction.

## Working with React Aria and tests

- S2 already includes React Aria behavior. Do not wrap an S2 menu, popover, field, or table in another React Aria state provider or focus scope. Use React Aria directly only for custom controls that S2 does not provide; load `react-aria-accessibility` for those.
- Follow the installed React Spectrum 2 [testing guidance](https://react-spectrum.adobe.com/testing.md) for component-level tests, and follow `testing-strategy` for the least-cost reliable check. For visible behavior, test the real rendered app; unit tests of props alone do not prove focus, layout, localization, or screen-reader output.
- **Test utilities:** `@react-spectrum/test-utils` (1.0.0-rc.2 at the snapshot) is a separate dev dependency that re-exports `@react-aria/test-utils` 1.0.0-rc.1. It expects `@testing-library/dom@10`, `@testing-library/user-event@14`, and React 18+. Create a helper first, then a tester: `const user = new User({ ... }); user.createTester('Table', { root })`, using semantic role queries. The rc.1 published PatternNames accept CheckboxGroup, ComboBox, Dialog, GridList, ListBox, Menu, RadioGroup, Select, Table, Tabs, and Tree; check the installed package's types before using any other name from a docs example. Pointer-based testers need pointer/mouse event setup as documented, and fake timers must be advanced after interactions and cleaned up. Do not query by generated S2 class names.
- When Chromium (or another browser) cannot compile the macro in a test runner, fix the test environment to use the project's real bundler setup rather than bypassing the styling path in production code.

## AI package and version migration

- `@react-spectrum/ai` is a product-facing AI UI library, not a coding assistant setting. It is installed separately and its components cover prompts, threads, responses, sources, feedback, and loading states. Do not assume a component exists in both packages or that its 0.x API is stable.
- S2 is **not** a drop-in restyle of React Spectrum v3. Imports, composition, and several props differ. The migration guide documents an official codemod and the `migrate-react-spectrum-v3-to-s2` skill where available. Do not present v3 snippets as S2 examples. Known renames/contracts from the guide include ActionBar replacing ActionBarContainer through the view's `renderActionBar`, Picker `selectedKey`/`defaultSelectedKey` becoming `value`/`defaultValue`, Picker/ComboBox using their own item/section types, Tabs receiving items through `TabList`, TableView load-more/loading props moving to the view, and Dialog close behavior moving through a render function. Verify any migration edit against the installed version.

## Current official references for agents

- [React Spectrum 2 documentation](https://react-spectrum.adobe.com/) and its [llms.txt](https://react-spectrum.adobe.com/llms.txt) index.
- [Getting started](https://react-spectrum.adobe.com/getting-started.md), [Styling](https://react-spectrum.adobe.com/styling.md), [Style macro](https://react-spectrum.adobe.com/style-macro.md), [Icons](https://react-spectrum.adobe.com/icons.md), [Testing](https://react-spectrum.adobe.com/testing.md), and [AI-assisted development](https://react-spectrum.adobe.com/ai.md).
- Component family, forms, selection, overlay, drag-and-drop, testing, and v3-to-S2 migration findings were read from the same React Spectrum 1.9.0 documentation set and release notes on 2026-12-18. Official migration skill: `migrate-react-spectrum-v3-to-s2`; AI package: <https://www.npmjs.com/package/@react-spectrum/ai>.
- Most documentation pages have a Markdown version by appending `.md` to the URL. Adobe also supplies an official Agent Skill (`npx skills add https://react-spectrum.adobe.com`) and MCP server (`npx @react-spectrum/mcp@latest`). Those are current-API references; this skill remains the library's cross-skill rule and handoff.

## Related skills

- `spectrum-design-foundations`: visual hierarchy, color roles, typography, spacing, states, and object styles.
- `spectrum-s2-composition`: app frame, navigation and container sizing, density, illustrations, brand, and inclusive layout.
- `spectrum-component-guidance` and `spectrum-content-design`: the design role and wording of components; use before choosing props.
- `spectrum-web-components`: the framework-agnostic Web Components implementation when React is not used.
- `react-aria-accessibility`: accessible behavior for custom React controls.
- `spectrum-visual-review`: rendered review of a Spectrum surface, now covering both S2 and SWC Gen 2.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`, `web-tables-and-filters`, `web-responsive-and-input`: complete Web behavior around the components.
- `interaction-motion`: motion purpose, timing, reduced-motion semantics, acceptance, and the Spectrum 2 suggested reference values.
- `testing-strategy`, `ui-evidence-and-recheck`: validation and rendered evidence.

## Sources

Official sources consulted on 2026-12-18 (Asia/Shanghai): the React Spectrum [home page](https://react-spectrum.adobe.com/), [getting started guide](https://react-spectrum.adobe.com/getting-started.md), [styling guide](https://react-spectrum.adobe.com/styling.md), [style macro reference](https://react-spectrum.adobe.com/style-macro.md), [icons guide](https://react-spectrum.adobe.com/icons.md), [testing guide](https://react-spectrum.adobe.com/testing.md), [AI guide](https://react-spectrum.adobe.com/ai.md), and [llms.txt](https://react-spectrum.adobe.com/llms.txt). This file is a library summary, not an Adobe publication; verify current API details against the installed version and the live pages.
