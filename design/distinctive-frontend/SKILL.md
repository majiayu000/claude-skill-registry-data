---
name: distinctive-frontend
description: Commits to a bold visual direction before building a new frontend (type pairing, palette, signature detail), then flags the default AI look in the code. Use when starting a new page, app or site that shouldn't look like a stock template.
---

# Distinctive Frontend

Generated UIs drift to the same page: Inter, a purple-to-pink gradient, a centred hero with two buttons, three feature cards with emoji, glass on everything, and "Unlock the power of". This skill makes the visual decisions first, builds with them, and then checks the code for the defaults that crept back in.

Use it for new UI. To tidy an existing UI into tokens, use ui-taste. To critique a page's copy and conversion, use landing-page-roaster. To copy a given mockup, use screenshot-to-component.

## 1. Pick a direction with the user

Before writing any UI, ask two questions: who is it for, and what should they feel or do in the first ten seconds? Then offer **3 contrasting directions**. Give each one a one-line rationale tied to this product and this audience:

> **A. Editorial:** a long-read layout with a serif display. It fits buyers who compare carefully and read before they book.
> **B. Instrument panel:** dense, mono numbers, one amber accent. Your users run it all day, and calm beats pretty.
> **C. Playful / toy:** chunky type and a bento grid. Parents pick it on a phone, one-handed.

`references/directions.md` has 8 worked directions: editorial, brutalist, organic, terminal, luxury, playful, swiss and instrument. Each comes with Google Fonts pairings, a contrast-checked palette, layout moves and motion notes. Use them as a starting point and adapt them; don't paste them in. Directions must differ in kind, not only in colour. Wait for the user to pick one, or to mix two on purpose.

## 2. Lock a small token set

Write the tokens down once, before the first component. Use CSS custom properties on `:root`, `@theme` for Tailwind v4, or `theme.extend` for v3.

- **Type:** 2 families, one for display and one for text, plus a mono only if the product needs one. Use a real scale of 5 to 7 steps from one ratio (1.2 to 1.333), with line-heights set per step. Inter, Roboto, Arial and the system stack are only allowed when chosen on purpose and named as the choice.
- **Colour:** real neutrals (paper, ink, muted, rule) and **one decisive accent**. Status colours are for status only. Check every text/background pair you plan to use: 4.5:1 for body text, 3:1 for large text and UI borders.

  ```bash
  python3 -c "import sys; sys.path.insert(0, 'scripts'); import default_look_check as d; print(round(d.contrast_ratio(d.parse_colour('#5c574d'), d.parse_colour('#f7f3ea')), 2))"   # 6.48
  ```
- **Spacing:** a scale with contrast, tight inside components and generous between sections. Don't use one value everywhere.
- **Radius, shadow and motion rules:** for example "0 radius, 1px rules, no shadows, 150ms fades". Write each as a rule, not as a list of values.
- **1 or 2 signature details:** a texture, a layout break, or a typographic move such as small-caps labels or oversized numerals. Use each in no more than three places.

Show the token block to the user before building.

## 3. Build with those tokens only

- Use only the tokens. A raw hex or pixel value outside them needs a reason.
- Choose the layout from the content. A comparison is a table. A process is a numbered list or a timeline. One strong product is a single column. Don't use a centred hero plus three cards by reflex.
- Use one primary action per view. A second action becomes a text link.
- Write real copy for the real product, with specific claims, numbers and examples. Never use lorem ipsum or "seamless" filler. If facts are missing, ask, or use `[TODO: …]` so nobody can miss it.
- Use an SVG icon set or no icons. Don't use emoji as icons.

## 4. Run the checker

```bash
python3 scripts/default_look_check.py src --direction editorial              # findings with file:line and fix hints
python3 scripts/default_look_check.py src --json > /tmp/look-before.json     # keep it to compare later
python3 scripts/default_look_check.py src --baseline /tmp/look-before.json --svg look.svg   # before/after card
python3 scripts/default_look_check.py src --allow default-font               # Inter is the deliberate brand face
python3 scripts/default_look_check.py src --fail-above 30                    # CI gate
```

The checker only reads files. It covers `.html .vue .svelte .astro .jsx .tsx .css .scss .less`, Tailwind classes in `class`/`className`/`cn()`/`clsx()`, `<style>` blocks, and font sources in `tailwind.config.*`, `next/font` and `@fontsource` imports. It skips `node_modules`, build output, tests, stories, minified files, stylesheets over 4,000 lines (usually generated themes), and the `public/` and `static/` folders. Name a file to scan it anyway.

| rule | flags |
|---|---|
| `default-font` | only Inter, Roboto, Arial, Helvetica, Geist or the system stack is declared (or nothing) |
| `purple-gradient` | indigo/violet/purple to pink/blue gradients, in CSS or `from-purple-* to-*` |
| `glass-everywhere` | `backdrop-blur` on 4 or more elements (modal overlays not counted) |
| `card-grid-reflex` | a 3-up grid of static icon + heading + text cards |
| `centred-hero` | a hero-sized first `<h1>` in a `text-center` block, followed by 2 or more buttons (404, error and sign-in screens skipped) |
| `emoji-icons` | 3 or more emoji used as icons |
| `rounded-everything` | most rounded elements use a radius of 16px or more |
| `uniform-spacing` | one padding/margin/gap value covers 45% or more of uses |
| `stock-copy` | "Unlock the power of", "Seamless", "Revolutionize", "Elevate your", "Supercharge", lorem ipsum… |
| `low-contrast` | resolvable colour pairs (literals, `:root` vars, Tailwind v3 palette) below WCAG AA |
| `no-focus-style` | `outline: none` / `outline-none` on a focusable element with no replacement |

The **genericness score** runs from 0 to 100, and **higher means more template-like**. This is the opposite of ui-taste's score. The weights are one `SCORE` dict in the script and are a heuristic. Exit codes: `0` ok · `1` score above `--fail-above` · `2` no UI files, or a bad path.

Fix the findings with the direction's tokens; the hints name its fonts, accent and layout moves when you pass `--direction`. Don't chase zero. A deliberate choice gets `--allow` and a line in the report. Then look at the rendered page, which the checker cannot see.

**Limits:** it scans with regexes. It cannot see the cascade, the Tailwind config's custom colours, components rendered from other files, or the page itself. `card-grid-reflex` and `centred-hero` read utility classes only, not layouts written in plain CSS, and a grid of entity cards over static or mock data can still be reported as feature cards. Contrast is checked only for pairs it can resolve, and uses Tailwind v3 hex values (v4 OKLCH shades differ slightly). Every "generic look" rule is opinion; `references/sources.md` separates the opinions from the WCAG facts.

## 5. Accessibility pass

- **Contrast:** check every token pair, including muted text and the accent used as text. Fix it by darkening the text, not by dropping the direction.
- **Focus:** give every interactive element a visible `:focus-visible` style, such as a 2px outline or ring with an offset, at 3:1 against its surroundings. Use the accent only if it reaches 3:1, otherwise use the ink colour.
- **Reduced motion:** wrap anything that moves in `@media (prefers-reduced-motion: no-preference)`, or turn it off under `reduce`. Keep the content and drop the motion.

For keyboard paths, labels, alt text, ARIA and a fuller audit, hand off to **a11y-fixer**.

## Report

- The direction chosen and why, and the token block.
- The checker's score, before and after, with the card if you made one.
- Each remaining finding, with the reason it stays.
- The a11y checks done, and what was handed to a11y-fixer.
- What you could not verify, such as the rendered page or dark mode.

## Rules

- Don't build before the user picks a direction, unless they explicitly say "just pick one". In that case, say which direction you picked and why.
- Don't add a UI library or font host the project doesn't use without asking. Google Fonts via `next/font` or self-hosted files are both fine.
- Don't copy another site's look, logo or copy. Directions are starting points, not clones.
- Contrast and focus findings are accessibility issues, not taste. Fix them even when the rest of the direction breaks the rules on purpose.
