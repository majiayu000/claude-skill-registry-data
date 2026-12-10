---
name: motion-vocabulary
description: Turns a vague description of a motion effect into the precise term and close alternatives, then maps it to a UEFN implementation surface. Use when someone says "the bouncy thing", "the slide-back effect" or "make it feel alive" and the team needs a shared name before prompting, reviewing or documenting it.
---

# Motion vocabulary

## Result

A short answer: the best term, one original one-line definition, up to two close alternatives with the difference, and the likely UEFN surface. If no term fits exactly, say so and build the description from the vocabulary instead of inventing a name.

## When to use

- A designer describes an effect by feel instead of by name.
- A prompt or task says "add juice", "bouncy", "snappy" or "smooth" with no shared reference.
- A review note needs to distinguish a crossfade from a shared-element move or a spring from a tween.
- Documentation needs consistent names for repeated UI and camera effects.

**When not to use:** choosing whether motion is appropriate (use `ui-motion-decisions`), reviewing existing motion (use `motion-review`), diagnosing frame drops (use `motion-performance`), implementing a screen (use `game-ui-designer` or `verse-ui-kit`), or creating world effects (use `vfx`).

## Workflow

1. Read for intent, not keywords. Map the sensation the person described: fade, travel, growth, resistance, sequencing, state change or attention.
2. Return the closest term first with a one-sentence definition. Keep it short; a naming question does not need an essay.
3. If two or three terms could fit, compare the visible difference in one line each. Name what changes: path, origin, overlap, physics or timing.
4. Say when a term is approximate and describe the effect using known pieces, for example a stagger of scale-in entrances.
5. Add the likely UEFN surface: Widget Animation for a fixed widget move, Verse interpolation for a value that depends on game state, a camera modifier for the whole view, a material parameter for a visual-only change or Niagara for world-space effects.
6. Stay inside the glossary below for names. If the effect is genuinely missing, say so plainly and use a descriptive phrase until the project adopts a term.
7. Do not start a design or implementation. Finish with the term and the handoff to the right skill.

## Core glossary

### Appearance

- **Fade** — opacity changes while the element stays in place.
- **Scale-in** — the element grows into its final size, usually with a fade.
- **Slide-in** — the element enters from an edge or offset.
- **Pop** — a scale-in with a small overshoot before settling.
- **Reveal** — content is uncovered by a changing mask or clip shape.
- **Hold feedback** — a fill or progress cue that confirms a deliberate press.

### Continuity

- **Crossfade** — one element fades out while another fades in at the same place.
- **Morph** — one shape changes into another shape.
- **Shared-element move** — the same visual element travels and changes size between states.
- **Direction-aware change** — forward and back use opposite travel directions.
- **Origin-aware growth** — a panel grows from the control that opened it instead of its own centre.
- **Collapse** — a section changes height to hide or show content.

### Sequencing

- **Stagger** — a group starts one after another with a small delay.
- **Orchestration** — several effects are timed to read as one event.
- **Delay** — time before an effect starts.
- **Duration** — time from start to finish.
- **Easing** — how speed changes during the effect.
- **Asymmetric timing** — the deliberate phase and the system reply use different durations.

### Physics and gesture

- **Spring** — motion driven by stiffness, damping and mass rather than a fixed curve.
- **Bounce** — a spring overshoots and settles.
- **Momentum** — motion carries velocity into the next state.
- **Rubber-band** — resistance and snap-back at a boundary.
- **Interruptible motion** — motion retargets from its current value when the player acts again.
- **Swipe-away** — a drag beyond a threshold dismisses the element.

### Attention and ambience

- **Pulse** — a gentle repeating change in scale or opacity.
- **Float** — a slow up-and-down drift for idle elements.
- **Orbit** — continuous travel around a point.
- **Shimmer** — a moving highlight over a placeholder.
- **Ticker** — numbers or text advance to a new value.
- **Typewriter** — text appears character by character.

### Quality and cost

- **Jank** — visible stutter from missed frames.
- **Frame budget** — the time available to draw each frame at the target rate.
- **Overdraw** — the same screen area is drawn repeatedly by stacked layers.
- **Reduced motion** — an accessibility variant that keeps meaning but removes travel.
- **Purposeful motion** — the effect communicates feedback, continuity, state or celebration instead of decoration.

## Errors (symptom, cause, remedy)

- **Answer is a paragraph:** the question asked for a name. Lead with the term.
- **Two terms compete:** the visible difference was not explained. Compare path, origin, overlap or physics in one line.
- **Invented term:** the effect was not in the glossary. Say it is approximate and describe it with known pieces.
- **Name became a design decision:** the skill drifted into implementation. Hand off to the right skill after naming it.
- **UEFN surface guessed:** game state was confused with fixed animation. Ask whether the value depends on gameplay before suggesting a surface.

## See also

`ui-motion-decisions`, `motion-review`, `motion-performance`, `ui-stress-test`, `game-ui-designer`, `game-feel-uefn`, `camera-audio-uefn`
