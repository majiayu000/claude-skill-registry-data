---
name: game-design-review
description: Runs a cross-discipline review of a UEFN or Fortnite game idea, prototype or design doc and turns vague feedback like flat, sluggish or unfair into a short, prioritized list of fixes. Use when a game needs a design triage before implementation, playtesting or republishing.
---

# Cross-discipline game design review

## Result

One review pass produces a small evidence-backed verdict: what the player is supposed to feel, where the design fails to deliver it, the concrete fix, and which specialist skill or test proves the fix. It does not implement the changes and it does not copy another game's answers.

## When to use

- Someone says the game is not fun, flat, sluggish, too hard, too easy or unfair and no one can name the cause.
- A design document or prototype needs a triage before the team builds more content.
- A private build is about to go to playtesters and the team wants a checklist that spans loop, difficulty, feel, UI, audio and presentation.

**When not to use:** implementing a specific fix (use the specialist skill named in the verdict), reading Creator Portal metrics (use `fortnite-analytics-coach`), fixing a Verse bug (use `uefn-logs`) or judging whether an imported mesh is affordable (use `asset-optimization`).

## Workflow

1. Write the intended player promise in one sentence: the decision the player makes and the feeling that decision should produce. If there is no decision, the loop has no game yet.
2. Check the core loop: risk and reward sit close together and scale with the same action. A risky choice must pay visibly; a safe choice must cost something. Do not solve balance by making every option identical; for numbers use `balance-check`.
3. Check difficulty and rescue (numbers: `balance-check`): alternate pressure and rest, keep retries fast, avoid dead ends, and provide help that does not humiliate the player. Verify a late joiner and two players acting at once.
4. Check rewards (numbers: `balance-check`): give something meaningful early, keep the next goal visible, tie rewards to what the player did well, and prefer unlocks or cosmetics over raw power in competitive play. Add audible and visual praise.
5. Check onboarding: open on a moment that shows the fun, teach inside real play, make every input answer, and allow skips and pauses for anything that delays control.
6. Check feel (detail in `game-feel-uefn`) in this order: impact stop, hit read, sound attack, screen response, anticipation pose, exaggerated contact pose and follow-through. Only then inspect jump weight, camera target and ledge rules.
7. Check readability: playable surfaces stand out from background, silhouettes remain recognizable, effects never bury the character, and UI text, colour, help text, remapping and accessibility fit the platform.
8. Check sound (detail in `camera-audio-uefn`): rank effects by how much they change the player's decision, keep the attack clear and the tail short, never leave ambience silent, and listen on more than one device.
9. Check tuning and debug: parameters live outside code, reload without a full rebuild, debug views exist, random seeds vary after a restart, and every change is rechecked after platform or engine upgrades.
10. Check presentation: store and thumbnail copy show real gameplay first, the promise matches the build, and the plan contains one committed concept rather than several safe options.
11. Return at most three findings by impact. Each row states area, observed symptom, broken principle, exact fix, owner skill and the evidence to recheck.
12. Hand each row to its specialist skill or to `playtester`. Stop reviewing; a review that also implements loses the independent second opinion.

## Errors (symptom, cause, remedy)

- **Review is a list of adjectives:** no symptom-to-fix mapping. Rewrite each note as observation, principle and action.
- **Everything is marked broken:** no prioritization. Keep the top three by player impact and leave the rest as follow-up.
- **Fixes flatten the game:** balance was treated as making all options equal. Keep the strength and adjust a different axis such as recovery or timing.
- **Feel improved but players still leave:** the problem was retention or onboarding, not impact. Re-check with `fortnite-retention-gamedesign`.
- **Solo build passes, multiplayer fails:** replication and late join were not in the checklist. Add two concurrent players and read both views.
- **Advice does not fit Fortnite:** a principle was copied from another genre or scale. Translate it to the island audience, platform and UEFN constraints.

## See also

`balance-check`, `fortnite-retention-gamedesign`, `game-feel-uefn`, `level-design-uefn`, `game-ui-designer`, `camera-audio-uefn`, `economy-sim`, `fortnite-title-description`, `playtester`, `uefn-profiling`
