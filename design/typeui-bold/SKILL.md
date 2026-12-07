---
name: typeui-bold
description: >-
  Dark-surface, heavy-type design system for maximum visual impact: Archivo Black
  display, near-black #111111 canvas, cerulean/teal accents, stadium-scoreboard
  energy. Use for marketing sites, product launches, gaming, fitness, media, and
  any UI where confidence and energy are the message. Adapted from TypeUI Bold
  (typeui.sh/design-skills/bold) for Agent Dev Ops.
---

# TypeUI Bold

Dark is the default canvas. Weight is the message. Impact and usability coexist.

## When this fits

Marketing sites, launches, gaming/fitness/media, startup landings, scoreboard-energy UIs. Prefer `bold-launch` when the canvas itself is saturated color instead of near-black. Prefer `viral-pop-landing` when the brief is DTC/social-ad continuity.

## Tokens

| Token | Value | Role |
|---|---|---|
| Primary | `#0077BC` | Actions, key interactive accents |
| Secondary | `#009866` | Supporting accents |
| Success | `#16A34A` | Confirmations |
| Warning | `#D97706` | Caution |
| Danger | `#DC2626` | Errors / destructive |
| Surface | `#111111` | Default background (not optional dark mode) |
| Text (light on dark) | near-white / soft gray | Body and headings on surface |

On dark surfaces use light text. Do not ship light-mode assumptions on this canvas.

## Typography

- **Display / primary:** Archivo Black (or equivalent heavy grotesque). Dense, condensed, imposing.
- **Mono:** JetBrains Mono for code/data.
- Desktop-first expressive scale; preserve visual weight when scaling down, do not merely shrink proportionally.
- Lean on weights 600–900 for the signature wall-of-type impact.

## Spacing

4px base: 4 / 8 / 12 / 16 / 24 / 32. Tight inside components; generous between sections so heavy type does not feel oppressive.

## Dark surface strategy

- Accents read hotter on `#111111` than on white
- Hierarchy is contrast-driven (brighter forward, dimmer back)
- Edge-to-edge immersion: avoid a white-frame "app chrome" feel on marketing pages

## Components

Build dark-native controls: light text, illuminated borders, blue/teal accents. Cover forms, data display, nav, overlays, and page patterns (pricing, auth, empty, onboarding). Every interactive control needs default / hover / focus-visible / active / disabled / loading / error where relevant.

## Accessibility

- WCAG 2.2 AA minimum; accessibility wins over spectacle
- Visible focus rings (primary blue or high-contrast white on dark)
- `prefers-reduced-motion` for all motion
- 44px+ touch targets
- Check every text-on-surface pair for real contrast on `#111111`

## Philosophy

1. Weight is the message
2. Dark is the default (only mode for this system)
3. Impact never excuses confusion

## Apply

Map these tokens into the project's semantic theme. Do not invent a parallel competing theme when the app already has one. For social-ad / DTC pop landings, combine with `viral-pop-landing` and keep one loud accent rather than both blue and teal fighting.
