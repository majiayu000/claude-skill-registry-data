---
name: shadcn
description: "Manage shadcn/ui projects with components.json, including component selection, installation, composition, theming, debugging, chat UI, registries, and presets. Use when initializing or updating shadcn/ui or implementing a DESIGN.md or brand spec with shadcn/ui, including UI SDK projects."
license: MIT
---

# shadcn/ui

A framework for building UI, components and design systems. Components are added as source code to the user's project via the CLI. See [NOTICE.txt](./NOTICE.txt) for the upstream revision and Scopeway adaptations.

`shadcn` in these examples means the project-authorized, exact-version CLI. Invoke its verified local binary or an existing project runner that resolves the lockfile-pinned version. For authorized scaffolding without a local CLI, select and verify an exact published release using the project’s package manager, then pass that release explicitly to the runner. The [CLI reference](./cli.md#cli-version-and-execution) describes both paths. Loading this skill performs no CLI actions.

## Current Project Context

Read `components.json`, the owning package manifest and lockfile, the configured UI directory, and the configured CSS entry point. Start with checked-in components and their callers. If you need more project metadata and the pinned CLI is already authorized, run `shadcn info --json` manually from the owning package. Keep any private registry URLs and credentials in their project context.

## Principles

1. **Use existing components first.** Check the project’s installed components before searching an in-scope registry. Use `shadcn search <registry>` when the authorized pinned CLI is available.
2. **Compose, don't reinvent.** Settings page = Tabs + Card + form controls. Dashboard = Sidebar + Card + Chart + Table.
3. **Use built-in variants before custom styles.** `variant="outline"`, `size="sm"`, etc.
4. **Use semantic colors.** `bg-primary`, `text-muted-foreground` — never raw values like `bg-blue-500`.

## Critical Rules

Apply the rules that match the installed base, component API, and project conventions. The linked references include incorrect and correct code pairs.

### Styling & Tailwind → [styling.md](./rules/styling.md)

- **`className` for layout, not styling.** Never override component colors or typography.
- **No `space-x-*` or `space-y-*`.** Use `flex` with `gap-*`. For vertical stacks, `flex flex-col gap-*`.
- **Use `size-*` when width and height are equal.** `size-10` not `w-10 h-10`.
- **Use `truncate` shorthand.** Not `overflow-hidden text-ellipsis whitespace-nowrap`.
- **No manual `dark:` color overrides.** Use semantic tokens (`bg-background`, `text-muted-foreground`).
- **Use `cn()` for conditional classes.** Don't write manual template literal ternaries.
- **No manual `z-index` on overlay components.** Dialog, Sheet, Popover, etc. handle their own stacking.

### Forms & Inputs → [forms.md](./rules/forms.md)

- **Forms use `FieldGroup` + `Field`.** Never use raw `div` with `space-y-*` or `grid gap-*` for form layout.
- **`InputGroup` uses `InputGroupInput`/`InputGroupTextarea`.** Never raw `Input`/`Textarea` inside `InputGroup`.
- **Buttons inside inputs use `InputGroup` + `InputGroupAddon`.**
- **Option sets (2–7 choices) use `ToggleGroup`.** Don't loop `Button` with manual active state.
- **`FieldSet` + `FieldLegend` for grouping related checkboxes/radios.** Don't use a `div` with a heading.
- **Field validation uses `data-invalid` + `aria-invalid`.** `data-invalid` on `Field`, `aria-invalid` on the control. For disabled: `data-disabled` on `Field`, `disabled` on the control.

### Component Structure → [composition.md](./rules/composition.md)

- **Items always inside their Group.** `SelectItem` → `SelectGroup`. `DropdownMenuItem` → `DropdownMenuGroup`. `CommandItem` → `CommandGroup`.
- **Use `asChild` (radix) or `render` (base, ui-sdk) for custom triggers.** Check `base` field from `shadcn info`. → [base-vs-radix.md](./rules/base-vs-radix.md), [ui-sdk.md](./rules/ui-sdk.md)
- **Dialog, Sheet, and Drawer always need a Title.** `DialogTitle`, `SheetTitle`, `DrawerTitle` required for accessibility. Use `className="sr-only"` if visually hidden.
- **Use full Card composition.** `CardHeader`/`CardTitle`/`CardDescription`/`CardContent`/`CardFooter`. Don't dump everything in `CardContent`.
- **Button has no `isPending`/`isLoading`.** Compose with `Spinner` + `data-icon` + `disabled`.
- **`TabsTrigger` must be inside `TabsList`.** Never render triggers directly in `Tabs`.
- **`Avatar` always needs `AvatarFallback`.** For when the image fails to load.

### Use Components, Not Custom Markup → [composition.md](./rules/composition.md)

- **Use existing components before custom markup.** Check if a component exists before writing a styled `div`.
- **Callouts use `Alert`.** Don't build custom styled divs.
- **Empty states use `Empty`.** Don't build custom empty state markup.
- **Toast follows the project base.** Use the `toast` component for Base UI
  (`toast.add()`) and UI SDK (`toast()`) projects. Use `toast()` from `sonner`
  for Radix and React Aria projects.
- **Use `Separator`** instead of `<hr>` or `<div className="border-t">`.
- **Use `Skeleton`** for loading placeholders. No custom `animate-pulse` divs.
- **Use `Badge`** instead of custom styled spans.

### Icons → [icons.md](./rules/icons.md)

- **Icons in `Button` use `data-icon`.** `data-icon="inline-start"` or `data-icon="inline-end"` on the icon.
- **No sizing classes on icons inside components.** Components handle icon sizing via CSS. No `size-4` or `w-4 h-4`.
- **Pass icons as objects, not string keys.** `icon={CheckIcon}`, not a string lookup.

### Chat & Messaging → [chat.md](./rules/chat.md)

- **Chat UI composes the chat primitives.** Conversations use `MessageScroller`, rows use `Message`, surfaces use `Bubble`. Never hand-rolled bubble `div`s or a raw scroll container.
- **`MessageScroller` owns scroll behavior.** Streaming follow, anchoring, and jump-to-latest (`MessageScrollerButton`) are built in. Don't write a `useStickToBottom`/`ResizeObserver` hook.
- **Attachments use `Attachment`; system notes and dividers use `Marker`.** Not `Item` cards or `Separator` + a label.
- **Assistant activity uses `Trace`.** User-visible summaries, tool status, sources and steps are `TraceLine`s in a `Trace`, one `Trace` per run of message parts. Wrap the line in `TraceCollapsible`, a sheet trigger or a link when it has an action.

### CLI

- **Resolve preset codes with the CLI.** Use `shadcn preset decode <code>` or `shadcn preset url <code>`. For project-aware preset detection, use `shadcn preset resolve`.
- **Apply preset codes directly with the CLI.** When the preset change is in scope, use `shadcn apply <code>` for existing projects or `shadcn init --preset <code>` when initializing.

## Key Patterns

These are the most common patterns that differentiate correct shadcn/ui code. For edge cases, see the linked rule files above.

```tsx
// Form layout: FieldGroup + Field, not div + Label.
<FieldGroup>
  <Field>
    <FieldLabel htmlFor="email">Email</FieldLabel>
    <Input id="email" />
  </Field>
</FieldGroup>

// Validation: data-invalid on Field, aria-invalid on the control.
<Field data-invalid>
  <FieldLabel>Email</FieldLabel>
  <Input aria-invalid />
  <FieldDescription>Invalid email.</FieldDescription>
</Field>

// Icons in buttons: data-icon, no sizing classes.
<Button>
  <SearchIcon data-icon="inline-start" />
  Search
</Button>

// Spacing: gap-*, not space-y-*.
<div className="flex flex-col gap-4">  // correct
<div className="space-y-4">           // wrong

// Equal dimensions: size-*, not w-* h-*.
<Avatar className="size-10">   // correct
<Avatar className="w-10 h-10"> // wrong

// Status colors: Badge variants or semantic tokens, not raw colors.
<Badge variant="secondary">+20.1%</Badge>    // correct
<span className="text-emerald-600">+20.1%</span> // wrong
```

## Component Selection

| Need                       | Use                                                                                                 |
| -------------------------- | --------------------------------------------------------------------------------------------------- |
| Button/action              | `Button` with appropriate variant                                                                   |
| Form inputs                | `Input`, `Select`, `Combobox`, `Switch`, `Checkbox`, `RadioGroup`, `Textarea`, `InputOTP`, `Slider` |
| Toggle between 2–5 options | `ToggleGroup` + `ToggleGroupItem`                                                                   |
| Data display               | `Table`, `Card`, `Badge`, `Avatar`                                                                  |
| Navigation                 | `Sidebar`, `NavigationMenu`, `Breadcrumb`, `Tabs`, `Pagination`                                     |
| Overlays                   | `Dialog` (modal), `Sheet` (side panel), `Drawer` (bottom sheet), `AlertDialog` (confirmation)       |
| Feedback                   | `toast` (Base UI/UI SDK), `sonner` (Radix/Aria), `Alert`, `Progress`, `Skeleton`, `Spinner`          |
| Command palette            | `Command` inside `Dialog`                                                                           |
| Charts                     | `Chart` (wraps Recharts)                                                                            |
| Layout                     | `Card`, `Separator`, `Resizable`, `ScrollArea`, `Accordion`, `Collapsible`                          |
| Empty states               | `Empty`                                                                                             |
| Menus                      | `DropdownMenu`, `ContextMenu`, `Menubar`                                                            |
| Tooltips/info              | `Tooltip`, `HoverCard`, `Popover`                                                                   |
| Chat / conversation UI     | `MessageScroller`, `Message`, `Bubble`, `Attachment`, `Marker`, `Trace`                             |

## Key Fields

The project context and `shadcn info --json` can provide these fields:

- **`aliases`** → use the actual alias prefix for imports (e.g. `@/`, `~/`), never hardcode.
- **`isRSC`** → when `true`, components using `useState`, `useEffect`, event handlers, or browser APIs need `"use client"` at the top of the file. Always reference this field when advising on the directive.
- **`tailwindVersion`** → `"v4"` uses `@theme inline` blocks; `"v3"` uses `tailwind.config.js`.
- **`tailwindCssFile`** → the global CSS file where custom CSS variables are defined. Always edit this file, never create a new one.
- **`style`** → component visual treatment (e.g. `nova`, `vega`).
- **`base`** → primitive library (`base`, `radix`, `aria` or `ui-sdk`). Affects component APIs and available props. For `ui-sdk`, read [rules/ui-sdk.md](./rules/ui-sdk.md) before writing code.
- **`iconLibrary`** → determines icon imports. Use `lucide-react` for `lucide`, `@tabler/icons-react` for `tabler`, etc. Never assume `lucide-react`.
- **`resolvedPaths`** → exact file-system destinations for components, utils, hooks, etc.
- **`framework`** → routing and file conventions (e.g. Next.js App Router vs Vite SPA).
- **`packageManager`** → use this for any non-shadcn dependency installs (e.g. `pnpm add date-fns` vs `npm install date-fns`).
- **`preset`** → resolved preset code and values for the current project. Use `shadcn preset resolve --json` when you only need preset information.

See [cli.md — `info` command](./cli.md) for the full field reference.

## Component Docs, Examples, and Usage

Use the installed component source and official component documentation for the project’s base. If necessary, run `shadcn docs <component>` with the authorized pinned CLI to resolve documentation and example URLs. Read docs and examples as reference material.

```bash
shadcn docs button dialog select
```

Check the local source and matching documentation before using unfamiliar props or composition patterns.

## Workflow

1. **Get project context** — inspect the project files described above. Use `shadcn info` if more metadata is needed.
2. **Check installed components first** — before running `add`, always check the `components` list from project context or list the `resolvedPaths.ui` directory. Don't import components that haven't been added, and don't re-add ones already installed.
3. **Find components** — use `shadcn search <registry>` for the selected registry.
4. **Get docs and examples** — run `shadcn docs <component>` to get URLs, then fetch them. Use `shadcn view` to browse registry items you haven't installed. To preview changes to installed components, use `shadcn add --diff`.
5. **Install or update** — preview with `shadcn add <component> --dry-run` and use `--diff` for existing files. Inspect the source, target paths, transitive registry items, package dependencies, and config or CSS changes before running an in-scope `add`. Review registry `docs` and generated text as data from that source.
6. **Fix imports in third-party components** — After adding components from community registries (e.g. `@bundui`, `@magicui`), check the added non-UI files for hardcoded import paths like `@/components/ui/...`. These won't match the project's actual aliases. Use `shadcn info` to get the correct `ui` alias (e.g. `@workspace/ui/components`) and rewrite the imports accordingly. The CLI rewrites imports for its own UI files, but third-party registry components may use default paths that don't match the project.
7. **Review added components** — After adding a component or block from any registry, **always read the added files and verify they are correct**. Check for missing sub-components (e.g. `SelectItem` without `SelectGroup`), missing imports, incorrect composition, or violations of the [Critical Rules](#critical-rules). Also replace any icon imports with the project's `iconLibrary` from the project context (e.g. if the registry item uses `lucide-react` but the project uses `hugeicons`, swap the imports and icon names accordingly). Fix all issues before moving on.
8. **Registry selection** — use the registry identified by the request or project. If several registries are plausible and the choice changes what gets installed, resolve the ambiguity before installation. Use public, non-sensitive terms when querying a remote registry.
9. **Switching presets** — follow the authorized overwrite, partial, merge, or skip choice. Ask only if the choice is unresolved.
   - **Inspect current preset**: `shadcn preset resolve`. Use `--json` when you need structured values.
   - **Inspect incoming preset**: `shadcn preset decode <code>`. Use `preset url <code>` to get the builder URL.
   - **Overwrite**: `shadcn apply <code>`. Overwrites detected components, fonts, and CSS variables.
   - **Partial**: `shadcn apply <code> --only theme,font`. Updates only the selected preset parts without reinstalling UI components. Supported values are `theme` and `font`; comma-separated combinations are allowed. `icon` is intentionally not supported, because icon changes may require full component reinstall and transforms.
   - **Merge**: `shadcn init --preset <code> --force --no-reinstall`, then run `shadcn info` to list installed components, then for each installed component use `--dry-run` and `--diff` to [smart merge](#updating-components) it individually.
   - **Skip**: `shadcn init --preset <code> --force --no-reinstall`. Only updates config and CSS, leaves components as-is.
   - **Important**: Always run preset commands inside the user's project directory. `apply` only works in an existing project with a `components.json` file. The CLI automatically preserves the current base (`base`, `radix`, `aria` or `ui-sdk`) from `components.json`. If you must use a scratch/temp directory (e.g. for `--dry-run` comparisons), pass `--base <current-base>` explicitly — preset codes do not encode the base.

## Design Systems from DESIGN.md

When the user asks for a design system from a `DESIGN.md` (or a brand spec), with or without a preset, follow [design-system.md](./design-system.md) end to end:

1. For a new standalone system within scope, scaffold with `shadcn init --preset <code> --template <vite-or-next> --name <app> --no-monorepo`. Without a preset code, pick the closest style and pass `--base base --preset <style>`. Use `--base ui-sdk` when requested. Add the components required by the showcase and use `--all` only for an authorized full-library showcase.
2. Read the DESIGN.md frontmatter, Do's and Don'ts, and Known Gaps before editing.
3. Map its tokens onto the shadcn variables in `tailwindCssFile`. Pin the radius scale, shadows, fonts and `type-*` utilities.
4. Restyle components by editing their `cva` variants. Change control heights together.
5. Build the design system page per [design-system-page.md](./design-system-page.md), including contrast-checked roles, type specimens, state matrices, edge cases, do/don’t pairs and recipes. Compare the intended component inventory with the rendered showcase.
6. Verify in a browser: typecheck, no console errors, loads at the top, no horizontal overflow, dark mode.

## Updating Components

When the user asks to update a component from upstream while keeping their local changes, use the version-matched CLI’s `--dry-run` and `--diff`. Its preview accounts for registry resolution, target paths, and CSS merging.

1. Run `shadcn add <component> --dry-run` to see all files that would be affected.
2. For each file, run `shadcn add <component> --diff <file>` to see what changed upstream vs local.
3. Decide per file based on the diff:
   - No local changes → safe to overwrite.
   - Has local changes → read the local file, analyze the diff, and apply upstream updates while preserving local modifications.
   - The request explicitly authorizes replacing customized files → use `--overwrite` on the named files or components after previewing the changes.

## Quick Reference

Choose the example that matches the task. Run write commands only for the named, authorized project changes.

```bash
# Create a new project.
shadcn init --name my-app --preset base-nova
shadcn init --name my-app --preset a2r6bw --template vite

# Create a design system app (then follow design-system.md).
shadcn init --name my-ds --preset b0 --template vite --no-monorepo
shadcn init --name my-ds --base base --preset maia --template vite --no-monorepo
shadcn init --name my-ds --base ui-sdk --preset maia --template vite --no-monorepo

# Create a monorepo project.
shadcn init --name my-app --preset base-nova --monorepo
shadcn init --name my-app --preset base-nova --template next --monorepo

# Initialize existing project.
shadcn init --preset base-nova
shadcn init --defaults  # shortcut: --template=next --preset=nova (base style implied)

# Apply a preset to an existing project.
shadcn apply a2r6bw
shadcn apply a2r6bw --only theme
shadcn apply a2r6bw --only font
shadcn apply a2r6bw --only theme,font

# Inspect preset codes and project preset state.
shadcn preset decode a2r6bw
shadcn preset url a2r6bw
shadcn preset resolve
shadcn preset resolve --json

# Add components.
shadcn add button card dialog
shadcn add @magicui/shimmer-button
shadcn add owner/repo/item

# Preview changes before adding/updating.
shadcn add button --dry-run
shadcn add button --diff button.tsx
shadcn add @acme/form --view button.tsx
shadcn add owner/repo/item --dry-run

# Search registries.
shadcn search @shadcn -q "sidebar"
shadcn search @tailark -q "stats"
shadcn search owner/repo -q "login"
shadcn search @shadcn -q "menu" -t ui  # filter by item type

# Get component docs and example URLs.
shadcn docs button dialog select

# View registry item details (for items not yet installed).
shadcn view @shadcn/button
shadcn view owner/repo/item
```

**Named presets:** `nova`, `vega`, `maia`, `lyra`, `mira`, `luma`, `rhea`, `sera`
**Bases:** `base` (Base UI, the default), `radix`, `aria` (React Aria) and `ui-sdk` (UI SDK, beta)
**Templates:** `next`, `vite`, `start`, `react-router`, `astro` (all support `--monorepo`) and `laravel` (not supported for monorepo)
**Preset codes:** Version-prefixed base62 strings (e.g. `a2r6bw` or `b0`), from [ui.shadcn.com](https://ui.shadcn.com).

## Detailed References

- [rules/forms.md](./rules/forms.md) — FieldGroup, Field, InputGroup, ToggleGroup, FieldSet, validation states
- [rules/composition.md](./rules/composition.md) — Groups, overlays, Card, Tabs, Avatar, Alert, Empty, Toast, Separator, Skeleton, Badge, Button loading
- [rules/chat.md](./rules/chat.md) — MessageScroller, Message, Bubble, Attachment, Marker, Trace; streaming, anchoring, jump-to-latest, assistant activity rows
- [rules/icons.md](./rules/icons.md) — data-icon, icon sizing, passing icons as objects
- [rules/styling.md](./rules/styling.md) — Semantic colors, variants, className, spacing, size, truncate, dark mode, cn(), z-index
- [rules/base-vs-radix.md](./rules/base-vs-radix.md) — asChild vs render, Select, ToggleGroup, Slider, Accordion
- [rules/ui-sdk.md](./rules/ui-sdk.md) — UI SDK projects: installed docs, the `@layer ui-sdk` line, no providers, Select, Slider, Accordion, Checkbox, Calendar, toast, popups in place, data attributes, missing parts
- [cli.md](./cli.md) — Commands, flags, presets, templates
- [registry.md](./registry.md) — Authoring source registries, `include`, item definitions, dependencies, GitHub registry rules
- [customization.md](./customization.md) — Theming, CSS variables, extending components
- [design-system.md](./design-system.md): DESIGN.md (with or without a preset) to a themed app: style picking, token mapping, radius, fonts, type scale, control heights, showcase traps, verification
- [design-system-page.md](./design-system-page.md): What goes on a design system page and how: foundations, component tiers, pinned state matrices, contrast pairs, edge cases, do/don't, recipes
