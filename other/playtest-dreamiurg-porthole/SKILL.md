---
name: playtest
description: This skill should be used before calling any gameplay or UI change done, and when asked to "playtest this", "would a kid understand it", "run the playtests", "why did the playtest fail or warn" or to add a playtest scenario. It covers sending an independent playtester, acting on what they find, and the automated suite.
---

# Playtest a change

Two different checks. An independent player finds out whether a kid can understand and enjoy it. The automated suite
finds broken layout and crashes. Neither replaces the other, and the player's comes first, because fixing it changes the
screens.

## 1. Independent play

`apps/porthole/docs/playtesting.md` says who plays, what goes in the brief, how much to play and when it is good enough.

Send the `playtester` agent, not yourself, with the brief described there. Call the player by role ("a child of 8"),
never by a name, invented or not: GitHub's Privacy check has a private word list that the local hook lacks, so a name
can fail there after the push. Act on what it finds, then have the affected
flow played again on the final build. A new game, a new mechanic or a story also goes through
[game-review](../game-review/SKILL.md); keep solution frames and the critic's findings away from the player. For
browser-only games use their documented entry point and tests. The simulator commands below apply to the shared runtime.

### After free play

Give the player only the probes relevant to the changed flow, after recording unaided attempts.

- **Discovery.** On a touch screen, try the inviting object itself, its edge and empty space. Can a miss
  suggest a real target without spending a turn or advancing the story? Try again after the cue fades.
  In the emulator keep the pointer visible. Moving it alone must give no clues.
- **Press and release.** Compare a still tap with a small wobble toward a neighbor, then a deliberate drag.
  Slide along a button, off it and onto another. Does the highlight just before lift predict what fires?
  Check that lifting cannot also activate the next screen. After a swap, tap the moved item and check
  which one responds.
- **Transitions.** Where controls reuse a spot, compare one tap with a relaxed double tap and a burst.
  Look for a skipped result, hidden words or an unintended exit. Check that deliberate repeats in play
  still work. Tap early during a preview. Dismissing it must not skip the page. If controls can hide,
  could the player discover how? Hide them and tap where Next was. Check the same line and controls return.
- **Detours.** Open a map or menu mid-task, then Back. Did you return to the exact line or partially
  solved puzzle? Revisit a location after finishing via a different route. Do greetings,
  destinations and rewards fit what happened, including a place skipped on the first trip?
- **Saved progress.** Leave after a meaningful change. Start a fresh process with the same profile and reopen
  through the launcher. Can the player infer the goal? Back out midway through a replay and reload. Compare
  the active task, progress and rewards with the original checkpoint. Finish a replay too. Check that the
  intended return path works and one-time rewards stay single.

## 2. The automated suite

```bash
make -C apps/porthole playtest                      # everything; report in build/playtest/report.md
python3 apps/porthole/tools/playtest.py 05_read     # scenarios whose file name contains this
```

Read the report to the end, contact sheets included. A FAIL and a WARN both fail the run: a target a little too small is
still too small for a child. Check the 24x22 logical pixel minimum in `apps/porthole/AGENTS.md`. The limits are in `audit()` in `tools/playtest.py`.

A new flow gets a scenario in `apps/porthole/tests/playtests/`. Turn a repeatable miss into the shortest
failing input sequence. Keep the real gap between presses, then assert the page or choice as well as
the screen. See [slow double taps](../../../apps/porthole/tests/playtests/15_shell_taps.txt) and the
[scenario syntax](../../../apps/porthole/docs/playtesting.md#scenario-syntax). Use `snap NAME` before a
hint fades and `sheet NAME` to keep the evidence. A box audit cannot see paint hiding a button.

`make test` alone proves nothing about a screen: most of those tests never draw a frame.
