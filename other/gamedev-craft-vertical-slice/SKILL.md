---
name: gamedev-craft-vertical-slice
description: "Scope and build a playable game prototype, refine the first session, or design a return loop after the ending. Use once the game's direction is agreed, when deciding what to build first or cut from a demo."
---

# Build a playable slice

Identify the player's promise in one verb and one consequence. “Deduce a suspect and see who trusts you” is testable. “Explore a rich world” still needs a decision.

**Starting fresh.** If no agreed concept exists, write one first with gamedev-craft-concept if installed. Pick the smallest situation that includes uncertainty, an action, readable consequences and a way to try again. Make one instance representative of the intended controls, camera, sound and response time. Stub the content pipeline or wider world if those are outside the question. For a social mechanic, paper cards and a facilitator can test the idea before any networking work. Identify what each role knows and the exchange that proves each player contributes. Use the project's budget, genre and session length to decide where to stop.

**Existing game.** Walk the first session from a clean test profile. Mark the first choice, first consequence, first recovery and first voluntary repeat. Compare that path with the experience promised by the game. Cut or defer screens that postpone it without helping the player decide. Keep essential context, consent and access settings available.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Final quality, narrow scope.** For a digital slice that will grow into the game, once placeholders have proven the core decision, bring the first stretch of play, such as the first 15 minutes, to the finished bar before adding breadth. Paper and throwaway prototypes skip this section.
- **Foundations that pay back.** Where the engine allows, and especially if replays, bots or online play are planned, start with deterministic rules on a fixed step, commands and a seed in and state and events out, so replays, bots, shared play and tests come cheaply. Give every action one timeline with a length and contact time that rules, animation and sound share.
- **Tools in the same change.** Ship each feature with its jump-to-state entry and its check, so the next session can reach and verify it.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: the slice plays from a clean start to its ending, a retry, and a skip that cannot fire the first action twice. Then run the checks in the last section and return the change with its evidence.

## Connect the beats

1. Give the player something to do with the opening information. In a visual novel the first meaningful action might be deciding whom to believe. Keep deliberate quiet and authored pacing.
2. Carry one cue through the transition to play, such as a light, sound or selected unit. Define when input changes owner. Test skipping and resuming so a confirmation cannot fire the first action twice.
3. Establish an ending that resolves the promise. If replay is a goal, let the same mechanics support a new question, such as a different solution, an optional challenge or revisiting a cleared stage. Preserve completion on restart.

## Evidence to return

Give a short sequence of playable beats, a cut list and a stopping test. For a build, check that a first-time player can make the choice, recognize the outcome and retry without narration from the developer. Separate what you observed from what still needs a player. Only expand the slice once you know what the next piece tests.
