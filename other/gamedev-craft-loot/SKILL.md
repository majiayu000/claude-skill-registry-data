---
name: gamedev-craft-loot
description: "Build, design or evaluate game rewards, drop tables, pity counters, progression pacing and rarity cues using reproducible simulations and player checks."
---

# Balance the rewards players actually use

**New economy.** Define a useful reward for each relevant play style and stage. Choose the decision it should create, how often a player gets a chance and what a duplicate is worth. Separate rarity, usefulness and excitement. A common item may complete a rare build.

**Existing economy.** Trace one acquisition end to end. Include eligibility, random draw, pity counters, duplicate handling, conversion, storage limits and whether the player saw and understood the result. Check that displayed odds and actual draw rules refer to the same eligible pool.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Budget drops.** In a combat game, each kill adds a share to a per-player budget by enemy type. A drop fires when the budget passes a randomized threshold, for example between 0.65 and 1.35. Make the first threshold low and force the first drop to be a clear upgrade.
- **Tiers and pity.** Keep tier weights per source, out of 1000. Carry pity counters per player that guarantee each upper tier by a set drop count. After several drops with nothing equipped, force a useful tier for the weakest slot.
- **Consumables.** Start from a base chance, about 8%, that falls as the player carries more. Raise it when the player is low and carries none, guarantee one after a dry streak, about 16 kills, and cap what can be carried.
- **Personal rolls.** Roll separately for every nearby player so sharing a party never costs anyone a reward.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: hundreds of seeded runs per player type asserting the drop count range, the interval between real upgrades, the first upgrade's arrival and parity between solo and party play. Then run the checks in the last section and return the change with its evidence.

## Simulate a distribution

1. Use the actual reward function against disposable state when possible. Otherwise state assumptions and compare a few fixed draws against the game. Keep a reproducible seed list.
2. Model different choices, play frequency and starting inventories. Include a short session, a specialist and a nearly complete collection. Compare variants on equivalent scenarios with enough repetitions to see whether conclusions stabilize.
3. Record time to first useful reward, longest drought, duplicate share, upgrade count and share still empty at the cutoff. Keep unfinished runs visible. If fewer than 90% reach a target, report that its 90th percentile lies beyond the observation window.
4. For independent identical rolls with probability p, check that the chance of no success after n rolls is near (1 − p) raised to n. Stateful pity and changing eligibility require the real sequence.
5. Check zero-weight pools, guaranteed rewards, cap boundaries and whether reloading can repeat an award.

## Check recognition

Reserve established colors for their existing meanings. Differentiate tiers through silhouettes, labels, light height or related sound motifs. Test recognition with audio muted and color removed. Observe actual choices after the drop.

Return a small cohort table, seed and rules, one proposed adjustment and the trade-off for other players. Keep the simulation distinct from playtest evidence.
