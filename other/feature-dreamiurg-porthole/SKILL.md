---
name: feature
description: This skill should be used when adding or changing anything a player can do or see in a Porthole game or in the launcher - a mechanic, screen, button, reward, unlock rule, setting or saved field - including requests like "add a new mode", "make the button do X", "add a new game", "add a hat to the shop" or "save the kid's choice". It covers settling the behaviour first, testing the rule before the screen, and what proves it works.
---

# Build a feature

Most bugs here come from two places: a screen that keeps its old state when it is opened again, and a reward or save
that goes wrong when the clock jumps or the power goes. Settle both before writing code.

## 1. State the contract

Write down, in a few lines:

- What the kid does, and why they would come back to it. Prefer making an existing loop richer over adding a separate
  activity to a menu; a lonely menu item is opened once.
- Entry, play, finish, replay, going back, and falling asleep in the middle.
- What pays once and what pays every time. Answer for a double tap, a restart, midnight and a clock set back.
- What is saved, and whether any order or id becomes permanent.

Read the app's `AGENTS.md`, the game's own, and its `docs/<game>/design.md`. A choice there usually has a playtest
behind it. If the feature needs to undo one, say so instead of changing it quietly.

For its pictures use `art`, for its words `content`. If the mechanic or the numbers are still open, use `game-design`
first. For a new game, a new mechanic or a story, use [game-review](../game-review/SKILL.md) to challenge the design and
review one playable sequence before repeating it across more levels. Plan [telemetry](../game-telemetry/SKILL.md) for
first-session questions where the game knows whether an action succeeded.

## 2. Test the rule, then build the screen

1. Write a failing test for the rule, without drawing. Cover the outcome and the ways progress could be lost or paid
   twice. For a saved field, load a real older save (`apps/porthole/docs/platform/saves.md`).
2. Write the smallest change in the style around it. No heap allocation while a frame is drawn: a slow frame shows.
3. Trace every way into and out of the screen. Leave nothing from the last visit visible.
4. Interrupt replay and reload. Check what should survive and whether the live game still holds the right progress.

## Device budget

For a port or large assets, measure one demanding scene early and the whole build before release. Pair the
[visual comparison](../art/SKILL.md) with these results.

- Run `make -C apps/porthole flash-report`. Compare firmware bytes and remaining space in **one OTA slot**
  before and after packing. Keep the static DRAM limit. Account separately for peak live buffers, decoder
  scratch space, framebuffers and PSRAM. Mark estimates and untested hardware paths.
- When hardware is available, time touch to first visible response and touch to next usable action.
  Compare cold and repeat visits. If preloading, take the predicted route, then try a detour mid-load.
  Do picture, text and targets agree? For downloads, slow down verification. A full progress bar while
  work continues looks like a freeze.
- For removable media try a matching pack, a missing or damaged file and an incompatible version. Preserve the
  save and offer a visible exit or retry. Check shared pins and release readers on exit and before sleep.
  Wake, request an uncached scene, then exit and reopen. A cached image can hide a broken remount.
- For new saves run the app contract, corrupt-save tests and `make -C apps/porthole run-test_nvs_budget`
  with all profiles accounted for.

## 3. Prove it

| Changed | Proof |
| --- | --- |
| Any rule | `make check` |
| Anything visible | look at it with the `tour` skill, then `make check`; the PR runs `make ci` |
| Radio, saves, clock, sleep, touch or tilt | the matching target in `apps/porthole/docs/platform/testing.md` |
| Something new for kids to find | an entry with the `kid-news` skill |
| Play or UI | `playtest`, with build and asset identities, findings and retests |
| A new game, a new mechanic or a story | the `game-review` stages too |

Update a brief or design doc only when a decision or a reason changed. Record the reason, not the code. Then use `ship`.
