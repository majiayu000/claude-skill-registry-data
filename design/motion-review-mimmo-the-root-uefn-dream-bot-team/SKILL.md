---
name: motion-review
description: Reviews existing UI motion in UEFN projects and returns ranked findings, concrete fixes and a clear verdict. Use when a HUD, menu, transition or feedback animation feels wrong, too slow, too busy or untrustworthy and someone needs an exact list of what to change.
---

# Motion review

## Result

A short findings table and one verdict. Each finding names the widget, animation or Verse call, the symptom, the cause, the fix and the evidence that supports it. The verdict is BLOCK, APPROVE WITH CHANGES or APPROVE; it never hides behind "looks fine".

## When to use

- A screen has motion already and the team disagrees about whether it feels right.
- A menu, reward reveal, HUD update or transition was added and needs a craft pass.
- A change to one widget animation may affect other screens that share the same pattern.
- Motion exists but nobody can say which part should stay, be reduced or be deleted.

**When not to use:** deciding whether a new moment should animate at all (use `ui-motion-decisions`), diagnosing dropped frames (use `motion-performance`), auditing every screen in a project (use `motion-audit-plan`), judging layout or visual style (use `game-ui-designer`), or reviewing world effects (use `vfx` or `game-feel-uefn`).

## Workflow

1. Define the surface: list only the widgets, animations, Verse interpolations and camera moves in scope. Record where each one lives and what triggers it.
2. Build a frequency map. Anything tied to aim, fire, repeated navigation or a fast gamepad confirm is judged hardest; occasional panels and rare rewards get more freedom.
3. Check that each motion has a job: feedback, spatial continuity, state change, bridging a jarring cut, teaching or celebration. If no job can be named, the first finding is deletion.
4. Check the player's task. Do not accept motion that moves data the player must read, delays an input, or hides a state change behind a long transition.
5. Check the ingredients: render transform, scale, alpha and colour are safe defaults. Flag widget layout changes, tree rebuilds per frame, full-screen alpha overdraw and anything that scales with list length.
6. Check direction and origin. A panel should grow from the widget or world point that opened it; a dismissable surface should leave the way it entered. Centred growth is only right for a true modal.
7. Check timing. Entering motion should settle quickly, movement of existing elements should ease in and out, deliberate holds should be slower than the system reply. Flag any duration that delays a repeated action.
8. Check interruption. Rapid toggles, selections and drags must retarget from the current value, not restart from zero. Note what happens when the player releases early or changes target mid-motion.
9. Check platform rules: reduced-motion path present, gamepad focus visible, touch does not rely on hover, and the effect reads at the project's target frame rate. If it can only be judged by feel, say so and give a specific playtest step instead of guessing.
10. Write findings in impact order: player-facing regressions first, then simplifications, then performance risks, then polish, then accessibility. One fix per row, with the location and evidence. Close with the verdict and the smallest set of changes that would earn approval.

## Errors (symptom, cause, remedy)

- **Everything is flagged:** no frequency map was written. Separate core-loop inputs from occasional screens first.
- **Review is only taste:** findings have no location or evidence. Add the widget, animation or Verse line and the observed symptom.
- **Fix list is huge:** each small imperfection became a blocking finding. Move polish after the regressions and cap the blockers.
- **Performance guessed from code alone:** a transition was called smooth without a device check. Mark it as needing profiling and hand it to `motion-performance`.
- **Approved motion fails in play:** feel was never tested. Add a short in-editor check with a real input device and record the result.

## See also

`ui-motion-decisions`, `motion-performance`, `motion-audit-plan`, `ui-stress-test`, `game-ui-designer`, `verse-ui-kit`, `playtester`

## Shared reference

`motion-audit-plan/references/shared-motion-checks.md` — frequency tiers, purpose categories and verification rules shared with `motion-audit-plan`.
