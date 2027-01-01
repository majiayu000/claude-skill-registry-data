---
name: design-dna
description: The user's all-in-one front-end design and motion skill, built from samples they collected. Use whenever designing or animating anything visual for this user - web pages, app UI, Figma designs, presentations/slides, components, landing pages, micro-interactions, transitions, loaders. Read before choosing layout, type, color, spacing or motion.
---

# Design DNA

An all-in-one front-end playbook. Every sample the user sends adds its best ideas here. Samples can be
unrelated, so this is a **library to pick from**, not one fixed style. Mix techniques and styles from
different samples when it serves the brief.

## The signature: continuous motion (top priority)
The user has confirmed this is what they value most, in their own words: "things continue changing into the other". [R1]
Protect it when time or scope is tight; cut decoration first.

- **Every scene or state change is a handoff.** Something on screen becomes, opens or carries into the next thing.
- **Plan the handoffs before building.** For each change write one line: *what leaves -> what it becomes*. If a line
  says "fade" or "wipe", look for a better link: a shared shape, object, position, colour or camera move.
- **Carry a thread through the whole piece:** a character, an object or a shape that the viewer can follow from start to end.
- **Make the change mean something.** The best handoffs explain the idea (a sentence's words become the flowchart).
- **Vary them.** Do not use one transition for every scene.

Reference: the FlowMind presentation. Its handoffs, with timings, are in `analysis/R1-presentations-review.md`; recipes
are under "Scene handoffs" in `references/motion-techniques.md`.

## How to use this skill
1. Read the **Principles** below. They apply to every job.
2. Pick techniques from `references/motion-techniques.md` that fit the moments in the brief
   (state change, loading, input, success, error, entrance...).
3. Pick or blend a look from `references/visual-styles.md`, unless the project already has a design system.
   An existing design system wins on look; techniques and principles still apply.
4. Follow the medium notes below for how to build it (web, app, Figma, slides).
5. For exact timings and frame-level detail, open the source note in `analysis/` (each technique cites it, e.g. [001]).

## Principles
- **Continuity over cuts.** Moving between states, the next state's main element should grow out of the current
  one (morph or shared element). Avoid hard cuts and generic slide/fade page swaps. [001] [002]
- **Start from the touch point.** Dialogs and panels grow out of the control that opened them, and close onto whatever
  matters next. [002]
- **Design shapes that can become each other.** Give an icon, its loader and its result the same stroke, colour and centre
  point, so each can morph into the next. [002]
- **Reuse what is on screen.** Loaders, progress and feedback are made from elements already visible, not stock
  spinners or toasts. [001] [002]
- **Progress should build.** Each loader pass adds or changes something, and it flows into the result without
  stopping or resetting. [002]
- **One focus at a time.** Clear secondary content quickly, then give the main moment the time. [001]
- **Personality lives in micro-interactions.** Small, specific motions (digit rolls, sliding focus, drawn
  checks) beat big decorative effects. [001]
- **Errors reverse, success resolves.** Play a failed action's motion backwards instead of shaking or flashing; on success,
  bring the pieces together into one calm final shape. [001]
- **Save the big moment.** Keep the flow quiet and contained, then spend one full-screen flourish on the real milestone. [002]

## Artwork
Supports the motion; it does not replace it. [R1]
- **Start from what the product already has:** mascot, illustrations, logo shapes, real screens, real objects. Look at its
  website and repo first. If it has a character, use it and let it react to what happens.
- **If it has little,** draw a few things that belong to its story (the person, their desk, the object being handled) in one
  consistent flat style, using the product's colours.
- **Draw things so they can move and change:** separate layers, simple shapes that can become the next shape.

## Default timing (when nothing more specific applies)
- Exit / clear secondary content: ~250ms, fade.
- Main morph or transition: ~450-550ms, smooth ease-out with a slight settle at the end (no big bounce).
- Staggered entrances: ~40ms between items, each ~300ms.
- Micro-interactions: 100-200ms.
- Success hold before moving on: ~800ms. [002]
- Milestone flourish: ~2s in total, built from overlapping 400-800ms stages, once per flow. [002]
- Always respect `prefers-reduced-motion`: swap morphs for short cross-fades.

## Medium notes
- **Web:** CSS transitions/`@keyframes` for simple cases; View Transitions API for shared-element morphs between
  states; Framer Motion (`layoutId`, `AnimatePresence`) in React; GSAP (Flip, MorphSVG) for complex choreography.
  Animate `transform`/`opacity`; morph shapes with SVG paths or `clip-path`.
- **Apps:** Flutter `Hero`, `AnimatedSwitcher`, implicit animations, custom painters for shape morphs;
  SwiftUI `matchedGeometryEffect`; Compose `SharedTransitionLayout`.
- **Figma:** build each state as a frame, keep layer names identical across frames so Smart Animate morphs them;
  use "Smart animate" with ease-out ~500ms; show micro-interactions as component variants with interactions.
- **Presentations:** carry one element across slides and morph it (Keynote Magic Move / PowerPoint Morph /
  Figma Slides Smart Animate) instead of slide transitions; stagger bullet entrances. For an animated HTML deck, build it
  as one film: a single seekable GSAP timeline with stops where the presenter clicks, so motion can run across scene
  boundaries. Follow one person's story, then keep the technical half moving the same way (follow one request with the
  camera) instead of switching to static diagrams. [R1]

## Never do
- Stock spinners when UI on screen could become the loader. [001]
- Shake/flash error animations. [001]
- Hard cuts between steps of one flow. [001]
- The same wipe or fade between every scene. [R1]
- Dialogs that pop up from nowhere when a visible control opened them. [002]
- Freezing or resetting a loader before showing success. [002]
