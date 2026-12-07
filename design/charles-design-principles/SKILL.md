---
name: charles-design-principles
description: "Builds and critiques UI on principles: few alignment lines, optical spacing, one style and one temperature, OKLCH colour, type by role, clean layers (fades, blends, masks, shadows), every state mapped, no visible waiting. Use when designing, building or critiquing a screen, component or design system, even one that just looks off. AI-looking UI goes to charles-unslop; finishing to charles-polish."
---

# Goal

An interface that looks considered before anyone polishes it: every element on a line something else already uses,
one style language, one colour temperature, type set by role, layers that combine without bugs, every state designed
and nothing waiting that didn't have to. Each decision comes with the principle behind it, so it holds in the next
screen too.

# Steps

1. **Sort the work, then read only what it touches.**

   | The work involves | Read |
   | --- | --- |
   | Placing things: alignment, padding, lists, navigation, forms, grids, hierarchy | [layout.md](references/layout.md) |
   | Borders, images, shadows, radius, icons, materials, fills | [style.md](references/style.md) |
   | Neutrals, palettes, tokens, gradients, overlays, blend modes, contrast, dark mode | [color.md](references/color.md) |
   | Text: sizes, leading, tracking, numbers, wrapping, truncation, fonts | [type.md](references/type.md) |
   | Opacity, blend modes, glass, cross-fades, masks, reveals, shadows, graphics drawn in code | [layers.md](references/layers.md) |
   | Values that follow scroll, pointer, drag or time; loops, arcs, layered motion | [motion.md](references/motion.md) |
   | Anything that changes state, loads, saves or waits | [states.md](references/states.md) |
   | Choosing between directions, tuning numbers, writing up a review | [process.md](references/process.md) |

   A whole screen or a design system touches all of them: read them all.

2. **Start from content and states, not from a layout.** Use the real content, including the hardest case (the
   longest name, a two-line title, forty rows, the empty state), and map every state before drawing one
   ([states.md](references/states.md)). Why: ideal content flatters every layout, and an unmapped state ships as a
   default.

3. **Build in this order, applying the principles below:** hierarchy and layout → style language → colour → type →
   layers → motion and response → waiting. Why: the early decisions decide whether the result looks designed at all;
   later ones can't rescue a wrong structure.

4. **Check before handing over.** Render it, look at it at its real size, and run the checklist at the end of each
   reference you used. Measure what has a number (count the verticals, the type sizes and the neutrals' hues; test
   contrast on the real surface). Squint at it, or blur the screenshot: the one primary thing must still read first.
   Phone UI gets a look on a real phone too (sticky hover, input zoom, safe areas, the keyboard); with no phone at
   hand, say that this check is still open. Leave mocked system UI (a status bar, a home indicator) out of the counts.
   Nothing is done until you've looked at it.

5. **Reviewing instead of building:** walk the same order as step 3, after interaction and the floors below, and
   report as [process.md](references/process.md#review) says. The first line is the verdict, one of three, word for
   word: **Blocked**, **Approve with changes** or **Ship it**. Then the Before | After | Why table with exact values.
   If nothing is wrong, say so; never invent findings.

# Principles

1. **Use the fewest invisible lines.** Every element snaps to an edge, spine or baseline already on screen; add a new
   line only when none works (2–3 dominant verticals per column). Why: "off" is usually one stray line.
2. **Balanced beats equal.** Icon side of a button 3px less padding than the text side (12 → 9); trim 4px above a
   title (20 → 16); centre icons on a spine. Why: icons and line heights carry space you can't see.
3. **One primary action per view; quiet the rest.** Emphasis comes from turning everything else down. Delete
   before arranging. Why: equal weight leaves no next step.
4. **One style language.** One icon library and stroke, one control-shape rule, one roundness family (nested radius =
   outer − border − padding, never below half the outer), one material per layer, fills that agree, strokes all or
   none. Why: inconsistency is the clearest sign nothing was decided.
5. **Edges are translucent.** Borders and rings in black or white at 6–10%, images outlined at 10% with
   `outline-offset: -1px`; one depth cue per surface. Why: solid grey goes muddy over shadows, photos and colour.
6. **One temperature.** Every neutral (text, surfaces, borders, the button behind the CTA) from one tinted family,
   about three of them; neutral fills as the text colour at 6–12%. Why: one cool grey in a warm screen feels wrong.
7. **Colour is perceptual.** Work in OKLCH; same-rank colours share L; darker shades turn hue toward their darker
   neighbour and gain chroma; gradients interpolate `in oklch`; scrims use eased stops. Why: HSL and RGB lie about
   what eyes see.
8. **Type by role.** At most 5 sizes; 45–75ch; unitless leading falling with size (1.1 display, 1.5 body); tracking
   +0.08em on capitals, −0.01em at 28–47px, −0.022em from 48px; tabular figures for numbers that change; real `…`
   `“ ”` `–` `—`; vertical measures on one base unit. Why: interfaces are mostly text.
9. **Layers composite on purpose.** Isolate components that blend; fade groups, not overlapping siblings; give each
   shared translucent edge to one cell; cross-fades keep 100% coverage (fade only the top layer, or `plus-lighter`
   on both in a wrapper of their own); glass is blur plus saturate; shadows are layered. Why: most subtle visual
   bugs are compositing.
10. **Mask, don't cover.** Fade content into the page with `mask-image`, not a coloured overlay; reveal with
    `clip-path`. Why: an overlay matches one background; a mask works on all of them.
11. **Values follow values through one function.** `mapRange` with a clamped, eased `t` for anything driven by
    scroll, pointer, drag or load; rubber-band with `pull / (pull + k)`; loops on sine waves with a phase offset per
    item. Why: one function covers headers, tilt, docks and meters without special cases.
12. **Motion carries meaning.** Arcs for travel, chains for repeated items, swaps that run both ways at once,
    everything interruptible, and a slow layered loop only on ambient things. Why: motion for its own sake is noise.
13. **Map every state.** States, the events between them, and modifiers that cut across them, reviewed in a
    playground rather than static frames. Why: the obvious one or two states are never all of them.
14. **Never make people wait for what you can predict.** Optimistic writes with a quiet revert, cached reads on the
    first frame, unavoidable work hidden behind something worth attention; block only what's irreversible. Why: what
    people feel is the wait, not the server time.

# Floors

These hold in every build and every review, before any of the above:

- Text at least 4.5:1 on its real surface (3:1 for large text and icons), in both themes.
- Hit areas at least 44×44px on touch and 40×40px on desktop, without overlapping; grow a small control's area with a
  pseudo-element and keep the visual small.
- A visible focus ring (`:focus-visible`, 2px, 3:1); a keyboard path to every action; real `<button>` and `<a>`.
- Hover only adds, inside `@media (hover: hover) and (pointer: fine)`; nothing is reachable by hover alone.
- Inputs at least 16px on phones, and zoom never disabled (no `maximum-scale`); nothing people must read under 12px.
- A reduced-motion path that keeps fades and drops movement.

# Deliver

- **Built or changed UI:** the code, in the project's own styling system and tokens, plus a short list of the
  decisions that weren't obvious, each with its principle number ("icon padding 12/9, principle 2").
- **A review:** the verdict first (Blocked, Approve with changes or Ship it), then the Before | After | Why table,
  with the current value, the target value and the principle each fix serves.
- **A question about one technique:** the rule, the value and the why, from the reference, in a few lines.

If the screen still looks generated, hand it to charles-unslop first; for a finishing pass checked frame by frame,
charles-polish; for how things move in detail, charles-ux-animation.
