---
name: motion-design
description: 'Design and implement purposeful motion for websites and interfaces: interaction feedback, scroll choreography, transitions, spring motion, reduced-motion support, accessibility, and frame-budget performance. Use when asked to add animations, motion effects, transitions, micro-interactions, or review motion design. Also matches: animacje, ruch, motion design, choreography, easing, springs, scroll animations.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# Motion Design

A practical skill for designing usable, intentional web motion without sacrificing accessibility or responsiveness. Preserve the existing design system and avoid adding animation libraries unless the project genuinely requires one.

## Workflow

1. **Name the purpose** of each animation: feedback, spatial continuity, state indication, explanation, or rare delight. If it has no user-facing purpose, leave it static.
2. **Map the interaction**: trigger, moving element, start/end state, interruption behavior, and how it exits. Keep the user's primary action available throughout.
3. **Choose the lightest tool**: CSS transitions for state changes; CSS keyframes for predictable ambient motion; Web Animations API for imperative one-off effects; JavaScript/requestAnimationFrame only for continuous input-driven motion; a library only for complex gesture-driven choreography.
4. **Prefer compositor-friendly properties**: `transform` and `opacity`. Avoid animating layout (`width`, `height`, `top`, `left`, `margin`) and never use `transition: all`.
5. **Use the project's existing timing/easing tokens**. Keep frequent product interactions fast; reserve longer timelines for rare, explanatory moments.
6. **Ship reduced-motion behavior with the feature**. Honor `prefers-reduced-motion`, remove nonessential movement and continuous loops, and preserve a clear immediate state change.
7. **Gate pointer effects** behind fine-pointer/hover capability; supply touch and keyboard equivalents. Stop ambient effects when hidden/offscreen where practical.
8. **Test interruption and performance**: rapid re-trigger, keyboard, touch, smaller viewport, background tab, reduced-motion emulation, and a mid-range device if available.

## Accessibility and comfort

- Never make animation the sole carrier of information.
- Avoid flashing, repeated scale/zoom, forced motion, and disorienting parallax.
- Keep focus stable when drawers or dialogs animate; opening/closing must work without animation.
- Respect both the operating-system reduced-motion preference and an in-product quiet-motion option.
- Do not autoplay prominent motion indefinitely; provide a pause/quiet control when effects are continuous.

## Performance

- Prefer transform/opacity; use `will-change` only after profiling identifies a real issue.
- Avoid high-cost animated blur, large shadow repainting, and per-frame DOM reads/writes.
- Batch layout reads before writes in pointer/scroll handlers; throttle or use passive listeners where appropriate.
- Pause decorative canvas or requestAnimationFrame loops when hidden, offscreen, or in quiet mode.
- Record what was measured versus inferred from code; a code inspection is not an FPS benchmark.

## Review checklist

- Is the purpose obvious and is motion proportional to the interaction?
- Does the animation remain interruptible and preserve current velocity where relevant?
- Are keyboard, touch, hover gating, and reduced motion covered?
- Does the non-animated state remain understandable?
- Does the code use existing tokens and avoid unnecessary dependencies?
- Were performance and browser/device limitations stated honestly?
