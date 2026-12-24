---
name: gamedev-craft-onboarding
description: "Build tutorials, lesson cards, stuck detection and waypoints, teach a mechanic through play, or fix intrusive tips and hints that fail to help stuck players."
---

# Teach a decision through play

Write down the first observable success and the misconception most likely to prevent it. Separate a player who never noticed the option from one who knows it but cannot execute it.

**New mechanic.** Offer an isolated, low-cost attempt with a visible result. Remove scaffolding on a second attempt. Only then combine it with a previously learned action. In a tactics game, teach cover and flanking separately before asking for both in a single turn.

**Existing sequence.** Inspect the last action before each failed attempt. Label failures as discovery, interpretation, execution or interference. A correct action rejected by input or collision needs a mechanics fix. Extra tutorial text can hide that defect.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **One lesson list, one card at a time.** Show a card after about a second of calm. Tick off each line as the player performs it and close the card when all are done. Never show a lesson to someone who has done the action. If a card stands for about 20 seconds unused, step it aside, bring it back later and cap showings. Store what was learned per player profile, or per machine when there is no profile, never per save.
- **Stuck detectors on the rules clock.** Count deaths in a section, about three and then three more. Watch for no progress, about 120 seconds without half a meter of gain, excluding fights. Catch repeated attempts, such as five jumps within a small radius in 40 seconds without gain. Notice calm standing, about nine seconds outside a fight, with a cooldown, unless the player is exploring or reading. One player gave up at a climb without dying or standing still, which only the attempt detector caught.
- **Waypoint.** Show it on a new step, after a fight and after about 12 seconds without getting closer, unless the player is exploring or reading. Keep a key that shows it at any time and an edge tab when it is off screen.
- **Prompts.** Draw glyphs from the active bindings and device. In shared play, show each player a prompt when that player first needs it.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: each detector against recorded traces, including a player who gives up without dying and one who solves the task while a card is queued. Then run the checks in the last section and return the change with its evidence.

## Decide when and how to help

1. Tie help to the current objective and a reachable next action. Use evidence such as repeated ineffective actions, missed turns or loops through the same junction. Discount paused time, reading, exploration and intentional waiting.
2. Offer the least revealing useful cue first. Escalate to a short demonstration or explicit instruction on request or repeated failure. Draw prompts from active bindings and provide a readable alternative to motion-only examples.
3. Queue automatic hints during danger or dialogue. Before showing one, recheck relevance and screen space. Cancel it when progress resumes, the target changes or the player dismisses help. Keep manual help available.
4. Save acknowledgement separately from demonstrated mastery. Avoid forcing returning players through a solved lesson.

## Check transfer

Try immediate success, repeated misses, an idle observer and a player who solves the task while a tip is queued. Swap input devices if supported. Check the first unprompted use in a different context. Report the trigger, suppression and reset rules alongside evidence of transfer or the next playtest needed.
