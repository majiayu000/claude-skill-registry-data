---
name: ide-ui-designer
version: 1.0.0
description: "Accessible, responsive browser IDE and code-editor UI craft: CodeMirror 6 vs Monaco, multi-pane shell, mode separation, Tab focus-trap escape, optimistic merge, inline diffs, forced-colors contrast. Use when designing or reviewing web IDEs, editors, or developer workspaces."
---

# Browser IDE and File-Editor UI Craft

How to structure accessible, responsive, high-density browser IDEs and code editors. Complements [ui-ux-architect](../ui-ux-architect/SKILL.md) (layout, flow, visual floor) and [ai-ux-designer](../ai-ux-designer/SKILL.md) (agentic interfaces inside editors).

## 1. Engine selection and lazy loading

Pick the editor engine from constraints, not habit.

- **CodeMirror 6** suits modular web IDEs that need a small bundle, mobile/touch reliability, custom languages/grammars, deep CSS custom-property theming, and tight React integration.
- **Monaco Editor** suits desktop-first tools that specifically require turnkey language services matching VS Code and can absorb a larger bundle and WebWorker setup.
- **Avoid hand-rolled `<textarea>` or `contentEditable` editors** for structured source code; reimplementing undo history, selection, search, folding, diagnostics and merge views reliably is rarely justified.
- **Lazy-load editor chunks** behind route or pane boundaries so non-editor views stay fast to boot.

## 2. Multi-pane IDE topology

Keep spatial anchors predictable across routes and window sizes.

- **Canonical regions:** slim vertical **Activity Rail** (primary destinations), resizable **Explorer / Tree** sidebar, primary **Editor / Split** canvas, collapsible bottom **Problems / Output** tray, optional docked **Assistant / Inspector** pane, and compact monospace **Status Bar**.
- **Fluid sizing with persistence:** use pointer- and keyboard-accessible splitters with sensible minimum pane widths; watch container size via `ResizeObserver` instead of raw window resize events; persist visibility, split ratios and collapsed panes per device.
- **Single scroll container per axis:** let each pane own its internal scroll without creating competing nested page scrolls.
- **Responsive collapse:** collapse sidebars to overlay sheets on tablet widths; on phones, replace the Activity Rail with a 3 to 5 item bottom bar, add a single-pane view switcher, and convert dense tables into card-per-row lists with zero horizontal page overflow.

## 3. Explorer trees, tabs and safety signaling

Operators must never confuse editable drafts with live targets or immutable snapshots.

- **Unmistakable mode separation:** never blend **mutable workspace drafts**, **live read-only targets**, and **immutable historical snapshots**. Separate them with distinct top-edge mode rails (e.g., 3 px accent strip), matching active tab underlines, explicit read-only banners, and clear status lamps.
- **Compact file tabs:** carry a leading file-kind badge, unsaved dirty dot, numeric diagnostic counter pill, accessible close control, and right-aligned actions (split view, diff toggle). Keep horizontal scrolling smooth when many tabs open.
- **Explorer mutations and live status:** show concise per-row markers (`A` created, `M` modified, `REF` referenced, `FAIL` failing check) plus a subtle active-write indicator (respecting `prefers-reduced-motion`).
- **Breadcrumbs:** render a single-line symbol trail (`Folder > File > Symbol`) where the current item does not link; on narrow viewports, prioritize trailing segments.

## 4. Keyboard focus trap and modal governance

A code editor intentionally captures `Tab` for indentation, which becomes a WCAG keyboard trap unless given an explicit escape hatch.

- **Tab-Moves-Focus escape hatch:** support releasing editor `Tab` capture with a documented shortcut (`Esc` or `Ctrl+M` / `Ctrl+Shift+M`). Reflect the active focus mode in the Status Bar and announce mode changes through an `aria-live="polite"` region.
- **Command palette reach:** expose navigation, file jump, layout toggles, pane focus and core commands via a global palette (`Cmd/Ctrl+K` or `F1`) so keyboard users can reach any surface without hunting through toolbars.
- **Modal dialogs and palettes:** strictly trap focus inside the open dialog, apply the HTML `inert` attribute to the background app shell so focus and clicks cannot leak out, close on `Escape`, and programmatically restore focus to the exact triggering element or editor selection on dismiss.

## 5. Concurrency, inline diffs and diagnostic-to-fix loops

Make editing alongside background jobs or collaborators safe and reversible.

- **Optimistic concurrency:** pair saves with `ETag` / `If-Match`. On `412 Precondition Failed`, never silently overwrite - open a non-destructive side-by-side or inline merge conflict view showing local vs remote changes so the user resolves explicitly.
- **Active-writer locking:** when an automated agent or background job owns the working tree, render buffers read-only with a clear banner explaining why and when editing unlocks, while keeping reading, searching and steering available.
- **Inline diff review:** support per-hunk Accept / Revert controls alongside batch actions, plus keyboard hunk jumping (`Alt+F5` / `Shift+Alt+F5`).
- **Diagnostic-to-fix loop:** keep Problems rows clickable to jump directly to exact `file:line:col` positions; pair compiler/validator diagnostics with plain-language causes, correlation IDs, and direct quick-fix or assistant handoff actions.

## 6. Syntax tokens, contrast and high-contrast resilience

Code editors pack more simultaneous hues than ordinary apps, so contrast discipline matters twice as much.

- **Semantic CSS variables everywhere:** map syntax roles (keywords, types, strings, numbers, comments, literals), gutter, active line, indent guides, selection, bracket match, diff additions/deletions, diagnostic severities, and mode rails to CSS custom properties. Never hardcode colors inside editor extensions.
- **Contrast over tinted surfaces:** verify `>= 4.5:1` contrast not only on default canvas backgrounds, but also over active-line highlights, selected tree rows, diff bands, and warning/error washes in every shipped palette (dark and light).
- **High-contrast / forced-colors mode:** ship `@media (forced-colors: active)` fallbacks preserving panel borders, focus outlines, top-edge mode rails, diff left-border bars, diagnostic underlines, and primary buttons using system colors (`Canvas`, `CanvasText`, `Highlight`, `HighlightText`, `LinkText`).
- **Tabular numerals:** apply `font-variant-numeric: tabular-nums` to line numbers, column counters, scan/timing metrics, addresses, and live numeric readouts so columns never jitter during updates.
- **Zoom and scaling:** verify toolbars, gutters, breadcrumbs and status strips up to 200% zoom with zero clipped labels or overlapping icons.

## 7. Review checks

Verify these in a real browser before shipping an editor or IDE change:

| Check | How |
|---|---|
| `Tab` trap has a working escape hatch | focus editor, toggle via `Esc` / `Ctrl+M`, confirm focus moves cleanly and status announces |
| Modals set `inert` and restore focus | open command palette and confirm dialog; verify background is unreachable and focus returns on `Escape` |
| `412` conflict never loses local edits | simulate stale ETag save; verify merge view shows both versions with explicit resolution |
| Inline diff review works by keyboard | step hunks via `Alt+F5` / `Shift+Alt+F5`; accept one hunk and revert another |
| Contrast passes on tinted surfaces | audit badges, diagnostics, diff lines and tree selections in both dark and light across every palette |
| `forced-colors` stays legible | emulate `forced-colors: active`; verify rails, diffs, squiggles and focus rings remain distinguishable |
| Layout holds across widths and zoom | check 320, 768, 1280 and 1920 px plus 200% zoom for overflow and clipped chrome |
