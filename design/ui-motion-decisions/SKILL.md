---
name: ui-motion-decisions
description: Decides whether an in-game UI moment should animate at all, then fixes its purpose, frequency, properties, curve and duration for UEFN screens. Use for HUD feedback, menus, transitions, reward reveals, Widget Animations and Verse-driven UI before any motion is built.
---

# UI motion decisions

## Result

One decision, not a menu of animation ideas: animate or stay instant, followed by a short recipe the implementer can hand to `verse-ui-kit`, `game-ui-designer` or the Verse coder. The recipe names the surface, purpose, frequency tier, properties, timing, interruption rule and the check that proves the motion helps.

## When to use

- A HUD, menu, shop, mission screen, spawn countdown or reward reveal needs feedback.
- A widget set asks for "make it feel alive" or "add a transition" without a stated reason.
- A screen changes state abruptly and players lose track of where a panel or item went.
- A designer and coder need the same vocabulary before they touch Widget Animations or Verse UI code.

**When not to use:** reviewing motion that already exists (use `motion-review`), finding why a transition drops frames (use `motion-performance`), designing the screen layout itself (use `game-ui-designer`), wiring focus and gamepad input (use `verse-ui-kit`), or making world-space effects and combat feedback (use `vfx` or `game-feel-uefn`).

## Workflow

1. Name the exact moment in one line: "reward card appears after a round", "weapon switch updates the HUD", "bet selection changes cost". If the moment cannot be named, stop.
2. Put it on a frequency tier. Every few seconds or tied to aiming, shooting or core navigation: no motion. Frequent menu navigation: only a tiny, fast acknowledgement. Occasional panel or reward: standard motion. First-run, win or unlock: this is where character is allowed.
3. Remove fast input paths. A shortcut, gamepad confirm or repeated selection should answer instantly; waiting for an animation makes the game feel laggy even when the frame rate is fine.
4. Name the purpose in one phrase: feedback, spatial continuity, state change, bridging a jarring cut, teaching, or celebration. "It looks cool" is not a purpose on a frequent surface.
5. Check function. Do not move the reticle, ammo count, damage numbers, objective text or any data the player must read while acting. Motion there decorates information the player needs.
6. Choose the cheapest UEFN tool that can express it: a Widget Animation for fixed widget motion, a Verse-driven interpolation for state-dependent values, a material or render-transform parameter for a simple visual change, or a camera modifier only when the whole view should react. Do not add Niagara for a flat UI panel.
7. Choose properties that do not reflow the screen: render transform, scale, alpha and colour. Avoid animating widget size, padding, desired size, visibility swaps that rebuild a widget tree, or layout properties that push other elements every frame.
8. Set timing in ranges, then test on the slowest supported platform. Routine UI acknowledgements sit around 80–160 ms; ordinary panels around 160–260 ms; large or rare reveals may go a little longer. Entering motion starts fast and settles; motion of something already on screen accelerates and decelerates; deliberate holds are slower than the system response. Keep the player's action and the game's reply asymmetric.
9. Decide interruption before building. Anything triggered twice quickly must retarget from its current value, not jump back to the start. A toggle, selection or hold-to-confirm needs a rule for release mid-motion.
10. Write the reduced-motion and platform rule at the same time: keep an alpha or colour acknowledgement, drop travel and bounce; confirm gamepad focus stays visible, touch input does not fire hover states, and the result reads at the project's target frame rate.
11. Return the decision and the recipe. If the gate says no motion, say so plainly and give the instant-state alternative instead.

## Errors (symptom, cause, remedy)

- **Menu feels slow:** motion sits on a repeated input path. Make that path instant and keep the effect for the occasional panel.
- **Panel appears from nowhere:** no spatial story was chosen. Grow it from the widget or world point that opened it, or fade it in with a clear anchor.
- **Reward moment feels cheap:** the purpose was "decoration" and no rarity tier was set. Reserve bounce, stagger and longer beats for first unlocks or wins.
- **HUD is hard to read:** numbers or objective text move while the player acts. Freeze the data and animate only the surrounding acknowledgement.
- **Two screens disagree:** each session invented its own values. Record the chosen ranges in the project's UI notes and reuse them.
- **Motion works on mouse but not gamepad:** focus and hover were treated as the same event. Drive the effect from selection state and keep focus visible.

## See also

`game-ui-designer`, `verse-ui-kit`, `game-feel-uefn`, `camera-audio-uefn`, `motion-review`, `motion-performance`, `ui-stress-test`
