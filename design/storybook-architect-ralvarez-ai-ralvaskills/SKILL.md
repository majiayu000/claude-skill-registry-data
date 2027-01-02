---
name: storybook-architect
version: 0.6.2
description: Storybook 11 standards - CSF3 stories, decorator and toolbar layers, play-function interaction tests, Vitest and a11y addons, MSW fixtures, visual regression, CI, and the agent skill/MCP surface. Use when writing or reviewing stories, configuring .storybook/, or deciding where UI proposals live.
---

# Storybook Architecture

Targets **Storybook 11** on **Node 22.12+** with TypeScript 5.9 or 6.x. Type-level rules live in [typescript-architect](../../languages/typescript-architect/SKILL.md), React component rules in [react-architect](../../frameworks/react-architect/SKILL.md), visual and accessibility standards in [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md). This skill owns stories, the `.storybook/` configuration and where stories live. See [STACK.md](STACK.md) for pinned dependencies and [RECIPES.md](RECIPES.md) for working configs.

## 1. Where Storybook belongs

- **Library Storybook for every shared UI kit**, and an **app Storybook** for multi-route apps. The app one unifies kit primitives, domain components, states and live style/shell comparisons instead of proliferating HTML mockups ([mockup-kit](../../frontend/mockup-kit/SKILL.md)).
- Once an app adopts Storybook, **new UI proposals go there**, not into `mockups/`. Cap temporary redesign lab files (`stories/labs/<round>/`): every lab kit or proposal file carries a backlog item that deletes the folder once the decision lands (prefer small per-proposal files over monoliths). Delete losing proposal stories after the decision lands; Git keeps history.
- Keep permanent stories for **shipped components and required states** only. A story that exists to show a discarded direction is clutter.
- Storybook is **dev tooling**: it never enters the production bundle, and its static output is never committed.

## 2. Setup and versions

- Storybook 11 with Node 22.12+. Upgrade with `npx storybook@latest upgrade`; never hand-edit generated addon entries or the framework's builder config. With TypeScript 7 installed, Storybook currently warns and drops Controls/args table inference unless TypeScript 6's compiler API is present; keep `tsc` type-checking as the gate and note the caveat when reviewing Controls.
- Enable the addons the team actually uses: `@storybook/addon-docs`, `@storybook/addon-a11y`, `@storybook/addon-vitest`, optionally `@storybook/addon-mcp`. Each addon is a maintenance cost.
- `.storybook/main.ts` stays minimal: `stories`, `addons`, `framework` and `staticDirs` (when serving `mockServiceWorker.js` or public assets). `docs.autodocs` was removed in Storybook 9+; autodocs is tag-driven via `tags: ["autodocs"]` in `preview.tsx` or story meta (requires `@storybook/addon-docs`). Everything else belongs in `preview.tsx` or the story.
- Pin the toolchain in `mise.toml` and record versions in [STACK.md](STACK.md), not in the skill body.

## 3. Story taxonomy and file layout

- **One story file per component**, co-located: `Button.stories.tsx` beside `Button.tsx`. Never a `stories/` dump folder that mirrors the app by hand.
- **CSF3 only**: the default export is the meta, each named export is a story object. No template functions, no `Template.bind({})`.
- Type both ends: `satisfies Meta<typeof Button>` and `satisfies StoryObj<typeof meta>`.
- `tags: ["autodocs"]` for docs generated from props; use MDX only when prose or layout beyond the generated page is needed.

```tsx
const meta = { component: Button, title: "Primitives/Button" } satisfies Meta<typeof Button>;
export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = { args: { children: "Save", variant: "primary" } };
export const Loading: Story = { args: { ...Default.args, loading: true } };
```

- Don't write a story for a one-off layout that isn't a component; that is a page or a mockup.
- A shared library keeps stories beside the component; an app keeps them beside the feature and reserves `src/stories/` for cross-feature pages, flows and proposals, or, when the app uses Storybook as its unified design-system workbench, mirrors the sidebar levels under `src/stories/` (`foundations/`, `primitives/`, `components/`, `screens/`, `labs/`). Full trees for both shapes, plus fixtures and decorators, in [RECIPES.md § Recommended file trees](RECIPES.md#recommended-file-trees).

### Sidebar layout

- Order by level, not alphabetically: `Docs/`, `Foundations/`, `Primitives/`, `Components/`, `Features/`, `Screens/`, `Flows/`, `Labs/`. The title is a path, so the hierarchy is deliberate.
- **`Docs/`** holds the introduction, tokens, accessibility and contribution MDX. **`Labs/`** holds proposal stories that are deleted once the direction is decided.
- Group a feature's stories under its feature name (`Features/Billing/InvoiceList`), never a flat list of component names.
- Set the order once in `preview.tsx` with `storySort`; don't rely on discovery order.

```ts
parameters: {
  options: { storySort: { order: ["Docs", "Foundations", "Primitives", "Components", "Features", "Screens", "Flows", "Labs"] } },
},
```

## 4. Args, argTypes and controls

- Every prop a human might tweak is an **arg with a control**. Don't restate TypeScript in `argTypes`; configure only what inference gets wrong (unions, enums, callback names).
- Disable controls for functions and complex objects, and pass a spied handler instead: `onClick: fn()`.
- `args` carries defaults; a story overrides with `{ ...Default.args, ... }` so a prop rename breaks one place.
- A story's render must be pure: no app store reads, no network calls, no route parsing. Provide those through decorators.

## 5. Decorators and the preview layer

- **Layer decorators and add only what the lower layer lacks**: global providers in `preview.tsx` (theme, router, i18n, style), feature context in a meta, one-off wrappers in a single story.
- Theme, palette, density and viewport are **toolbar globals**, not one story per combination. Declare `globalTypes` once and read `context.globals` in the decorator. Because Vitest `test run` only executes stories under `initialGlobals`, pair toolbar globals with explicit theme-override stories (`globals: { theme: "dark" }`), Chromatic `modes`, or a Vitest global matrix so dark and alternate palettes are exercised in CI. Responsive preview stories switch `globals.viewport` (not fake CSS container widths) and omit extra wrapper chrome so captures reflect the real viewport. For Docs pages showing multiple breakpoints side by side, render real `<iframe>` containers so CSS `@media` queries fire (`<div>` width boxes only trigger container queries).
- **Preview CSS must match the production default style layer.** Toolbar toggles may switch styles for comparison, but never define the sole copy of the default token layer inside `.storybook/preview.css`; otherwise promoted layouts diverge from the app's root `data-*` attributes.
- **Shared lab chrome kit:** multi-view redesign labs reuse one shared shell, card, note-grid and icon wrapper so proposals compare layout differences on identical chrome.
- Decorators render the **real providers**, not hand-rolled fake contexts; a story that passes only because the provider was faked proves nothing.
- Keep decorator order stable and document it in the story file when it matters.

## 6. Interaction tests with play functions

- Use `play` for behavior that matters: opening a menu, keyboard navigation, form validation, optimistic state.
- `canvas` scoping with `within`, `userEvent` over `fireEvent`, `expect` from `storybook/test`.
- **No sleeps.** Await every `userEvent` call and use `findBy*` for async state.
- One behavior per play, and name the story for the state it reaches: `Open`, `InvalidEmail`, `Submitting`.
- Play functions test the component's behavior, not business logic; pure logic stays in Vitest unit tests.
- The Vitest addon runs stories as tests; a story without `play` is still a render + a11y test.

## 7. Data in stories

- **Static fixtures** for presentational stories; typed, small and readable. Freeze the wall clock via a clock decorator or provider for relative-time stories so timestamps never drift visual baselines.
- **MSW handlers** for stories that fetch. One handler set per domain, reset between stories.
- Never point stories at production APIs, real customer data or secrets.
- Loading, empty, error and success are **four stories**, not one story with knobs.

## 8. Accessibility

- The a11y addon (axe) must be clean for every story. In CI set `parameters: { a11y: { test: "error" } }` so violations fail instead of warn.
- Check contrast **per theme, style, palette and locale variant**, not only the default toolbar state (`initialGlobals`). Use explicit override stories (`globals: { theme: "dark" }`), Chromatic `modes`, or scripts running axe/Vitest Storybook across `light`/`dark`, the style axis (`sharp`/`hybrid`/`soft`), and locales where copy changes. When a kit uses an injectable labels provider, add a non-English label story variant to prove layout survives longer copy.
- Cover the keyboard path in a play function or document it in the story's `parameters.docs.description`.

## 9. Visual regression

- Chromatic (or Playwright screenshots) only on **deterministic** stories: no animation, fixed clock, mocked network, stable data.
- Disable snapshots for genuinely nondeterministic stories with `parameters.chromatic.disableSnapshot`, never to hide a real diff.
- Review every diff before accepting. A changed baseline is a decision, not a formality.
- When an app maintains both app-route and Storybook screenshot baselines, keep them in separate directories and refresh only intentional diffs (never silently inside unrelated work).

## 10. CI and headless runs

- `storybook build` on every PR to catch broken imports and stories that don't compile.
- `test run --changed` via the Vitest addon for the fast PR gate; the full run plus a11y on `main`.
- Fail on a11y errors, not warnings.
- Never publish the static Storybook publicly without review; fixtures can leak names, PII or internal flows.

## 11. Agent surface

- **Skills + CLI** is the default agent workflow: repo-local skills in `.claude/skills/` or `.agents/skills/`, a `## Storybook` section in `AGENTS.md`, and the `/component-docs`, `/write-stories`, `/test-stories`, `/ui-review` skills. Install them with `npx storybook automigrate skills`.
- **MCP addon** (`@storybook/addon-mcp`) exposes tools at `http://localhost:6006/mcp` only while the dev server runs. Register it project-scoped and prefer the CLI path when no server is up.
- Verify with `npx storybook tools test run --changed` before claiming a story works; the agent's word is not the result.
- Never let an agent add a story that imports app routers or global state directly; it goes through a decorator.

## Hard constraints

- Never disable a11y checks or snapshots to make CI green.
- Never commit `storybook-static/` or any built Storybook output.
- Never ship Storybook packages in the production dependency graph; they are `devDependencies`.
- Never use `sleep`, fixed timeouts or `fireEvent` in a play function.
- Never let a story hit a real backend, a real clock or real randomness.
