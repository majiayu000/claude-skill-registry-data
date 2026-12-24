---
name: gamedev-craft-encounters
description: "Build, design or rebalance enemy packs, attack telegraphs, bosses and timed hazards when attacks feel unfair, encounters end before enemies act or patterns force long waits."
---

# Balance the opportunity to respond

**New encounter.** Write the intended read, decision, action and consequence. Introduce an unfamiliar rule in a safe situation or a recoverable opening. Combine known demands only after the player has a chance to recognize each. For turn-based play, express openings in legal actions and resource costs.

**Existing encounter.** Review an actual loss and an unexpectedly easy win at the normal camera and difficulty. Mark the first perceivable cue, target lock, earliest harm, last harm, recovery and next legal response. Include camera occlusion, input delay, travel and forced animation time.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Telegraphs from the action timeline.** Set a minimum wind-up, starting near 0.45 seconds for ordinary enemies and 0.9 for bosses. Track the target for about the first half, then commit. Fill the warning exactly to the hit frame using the rules' own shape. By default, keep telegraphs as long for larger parties and higher difficulty, and let an assist or accessibility option lengthen them.
- **Attack tokens.** Limit simultaneous attackers per player, about two or three melee and one ranged, with a short gap between starts, about 0.3 seconds. Spread attackers on a fan of angles around the target.
- **Waves as data.** Release the next wave when at most a set number remain, after a short pause. Wake enemies that have idled too long so nobody hunts for a straggler.
- **Phases as one table.** For each phase store health, how long the opening stays, the pause between attacks, warning length and a minimum gap between punishments. Teach the rule somewhere nothing can hurt before the fight. Fill stagger by the weight of the skill, not the number of hits.
- **Tune from simulation.** Set health from simulated fights against a target duration and rerun when a new ability lands. With more players, raise life, raise damage modestly and keep telegraphs fixed. Offer an assist after repeated deaths in a hard fight, for example the third, and soften optional modifiers per wipe up to a cap.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: a bot clears every pack, fight length stays in its range and each telegraph fill ends on its hit frame. Then run the checks in the last section and return the change with its evidence.

## Diagnose the lost decision

- **Unreadable attack.** Align warning geometry and timing with the real damage volume. If the source goes offscreen or underground, keep a directional or positional cue until the danger has passed. Cancel obsolete warnings on interruption.
- **Unreachable opening.** Compute the ready time after required evasion and approach. Compare the earliest valid hit including wind-up with the closing instant. An opening from 2.0 to 2.8 seconds gives no opportunity if the first hit lands at 2.9. Account for overlap between movement and wind-up.
- **Idle waiting.** Measure the longest gap with no useful choice. Allow preparation, positioning or an alternate route if the wait adds no meaningful tension.
- **Packs die before acting.** Compare first-action time against time to defeat across weak, typical and strong builds. Try spacing, cover or staggered arrivals before scaling durability. Preserve deliberate power moments.

## Check the change

Change one variable and replay equivalent encounters with different approaches. Check boundary hits, cancelled attacks, overlapping hazards and consecutive phases. Separate simulation outcomes from human readability. Return the timeline, the trade-off and a concrete regression case for the strongest and weakest viable approaches.
