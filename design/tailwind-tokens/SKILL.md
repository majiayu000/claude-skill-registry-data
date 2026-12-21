---
name: tailwind-tokens
description: Style UI with Tailwind CSS v4 driven only by design tokens from one root file - @theme with the defaults cleared, no arbitrary bracket values, no inline style numbers, themes, component reuse instead of @apply. Use for any styling, colour, spacing, token or theme change, or when the user mentions Tailwind, tokens, hardcoded values or CSS.
metadata:
  stage: stack
---

# Tailwind with tokens

## Goal

One source for every visual value, so the UI stays consistent and small.

## Rules

### One root

- One token file is the only place values are written. Its path is named in
  `.agents/project.md` (for example `packages/tokens/src/tokens.css`):

```css
@import "tailwindcss";

@theme {
  --*: initial;
  --spacing: 4px;
  --color-app: oklch(...);
  --color-panel: oklch(...);
  --color-ink-1: oklch(...);
  --radius-field: 7px;
  --text-body: 13px;
  --font-sans: "Inter", system-ui, sans-serif;
  --ease-out: cubic-bezier(...);
}

@custom-variant light (&:where([data-theme=light], [data-theme=light] *));
```

- `--*: initial` removes Tailwind's defaults: only our tokens exist.
- Names describe the role (`panel`, `ink-2`, `field-hover`), never the value (`gray-800`).
- Light theme overrides the same names; components never branch on theme.
- TS code (canvas, export) reads tokens from the package's TS export, generated from or tested against the CSS.

### Using it

- Only theme classes: `bg-panel p-3 rounded-field text-body`.
- No arbitrary values: no `w-[211px]`, `bg-[#111]`, `[--x:1]`, no `style={{ width: 12 }}`.
  Need a new value → add a token.
- Dynamic values (canvas size, drag position) go through CSS variables set by code, never literal class strings built at runtime.
- Class names are complete strings (Tailwind scans source; `bg-${c}` breaks).
- Reuse through components, not `@apply`. `@utility` only for a true one-line utility.
- Merge conditional classes with one helper (`cn`/`clsx` + `tailwind-merge`), not string concat.

### Checks

- Lint: `eslint-plugin-better-tailwindcss` with `no-unknown-classes`; a test next to the token file scans source files and fails on bracket values, hex, `rgb(`, and px literals outside `tokens.css`.
- Unverified: whether the lint plugin can block arbitrary values by itself; the scan test covers it either way.

### Speed

- `@tailwindcss/vite` plugin; one CSS entry; no runtime CSS-in-JS.
- Animate only `transform` and `opacity`; respect `prefers-reduced-motion`.

## Output

Styles with zero raw values outside the token file; review lists every raw value as a finding.

## References

- Theme variables and `--*: initial`: https://tailwindcss.com/docs/theme
- Reusing styles: https://tailwindcss.com/docs/styling-with-utility-classes
- eslint-plugin-better-tailwindcss: https://github.com/schoero/eslint-plugin-better-tailwindcss
