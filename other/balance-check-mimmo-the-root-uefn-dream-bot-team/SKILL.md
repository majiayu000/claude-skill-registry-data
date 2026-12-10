---
name: balance-check
description: Finds balance failures in a UEFN or Fortnite game — overpowered or useless options, broken progressions, dominant strategies and unfair rewards — and returns a short ranked list of fixes with a repeatable check. Use when weapons, abilities, upgrades, economy or difficulty feel wrong.
---

# Balance check

## Result

A balance review ends with a small table: what is out of line, the evidence, the intended target, the single knob to change and the test that proves the change. It does not produce a long theory document and it does not flatten every option into the same thing.

## When to use

- One weapon, class, vehicle or ability is picked far more or far less than the rest.
- Players report that a challenge is impossible, trivial or not worth the risk.
- An upgrade path, shop or reward curve stops motivating after a few minutes.
- A strategy wins every time and removes meaningful choice.

**When not to use:** designing an economy from zero (use `economy-sim`), fixing impact or animation feel (use `game-feel-uefn`), reading Creator Portal metrics (use `fortnite-analytics-coach`) or debugging a Verse error (use `uefn-logs`).

## Workflow

1. State the fairness target and audience: casual, competitive, solo or squad. A number is only wrong relative to this target.
2. List the knobs that can change: damage, cooldown, recovery time, range, cost, availability and risk. Do not touch an asset before this list exists.
3. Gather evidence from two sources at least: a repeatable in-editor check and player observations or session data.
4. Compare each option against the promise in the design. Keep strengths; adjust a different axis when one option dominates.
5. Check the progression: each upgrade must change a decision, not just increase a number. Look for dead levels and rewards that arrive too late to matter.
6. Check degenerate play: safe farming, infinite combos, camping, spawn abuse and any move with no counterplay.
7. Check multiplayer: the same value behaves differently with two players acting at once or a late joiner. Verify authority for anything that grants score or items.
8. Propose one change per finding and name the expected direction. Do not bundle three nerfs into one verdict.
9. Re-run the same check with the same script or playtest steps and record before and after values.
10. If the fix breaks the option's identity, revert it and solve the problem on another axis.

## Errors (symptom, cause, remedy)

- **Everything is marked overpowered:** no fairness target was written. Define the audience first.
- **Nerf made the option boring:** the distinguishing strength was removed. Restore it and adjust recovery or cost.
- **Solo numbers pass, squads fail:** team interactions were ignored. Re-check with the real player count.
- **Fix moved the problem:** the dominant strategy switched to the next cheapest option. Review the whole option set, not only the complaint.
- **Verdict has no evidence:** only an opinion was recorded. Add a repeatable check or observed player result.

## See also

`economy-sim`, `game-design-review`, `fortnite-analytics-coach`, `playtester`, `tester`
