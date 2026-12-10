---
name: vertical-slice
description: Builds the smallest complete playable slice of a UEFN island — core loop, one area, one encounter, minimal UI and one reward — so the team can judge the real game before expanding content. Use at pre-production or when a project has many features but no convincing loop.
---

# Vertical slice

## Result

One short, finishable build that proves the promise of the island. It contains enough content to reach the core feeling and an exit condition, but no wide content, no final polish and no systems that can be postponed.

## When to use

- An idea needs a real playable proof before more maps or modes are produced.
- A project has many partial systems but no end-to-end experience.
- A private build is needed for an early observed playtest.

**When not to use:** a throwaway idea test with no production intent (use `prototype`), a full release checklist (use kit gates), or polishing a finished map (use `game-feel-uefn`).

## Workflow

1. Write the promise in one sentence: what the player decides and what they should feel in the slice.
2. Define the slice boundary: one area, one main mechanic, one encounter family, one reward and one clear end state.
3. Cut every feature that does not change the player's decision in that boundary. Record it as postponed, not deleted.
4. Build the shortest path from spawn to the core action. No long intro or tutorial text before the first meaningful choice.
5. Wire the minimum supporting devices, Verse logic and UI needed for that path; support devices stay outside the play area on their stand.
6. Add readable feedback for the core action and one reward that proves the loop closed.
7. Run the slice with at least two players and one late joiner. Check that the end state can be reached every time.
8. Observe without explaining the design. Note where players hesitate or ask what to do.
9. Decide PROCEED, FIX or STOP from observed behaviour, not from feature count.
10. Only after a decision, expand the slice into a roadmap with the postponed items ranked.

## Errors (symptom, cause, remedy)

- **Slice is a small full game:** too many systems were included. Cut until one decision drives the whole build.
- **Players never reach the core action:** onboarding or spawn path was not part of the slice. Shorten it.
- **Slice cannot be finished:** no exit condition. Add a clear end and a repeatable reset.
- **Feedback is "nice but empty":** reward was added as an asset, not as a consequence of player skill. Tie it to the core action.
- **Solo slice passes, squad fails:** multiplayer boundary was ignored. Re-run with two clients before deciding.

## See also

`prototype`, `game-design-review`, `playtester`, `uefn-session-regression`, `islandsettings`
