---
name: tour
description: This skill should be used to see what a Porthole screen looks like without a board - "take a screenshot", "show me the screen", "does the text fit", "walk through the flow", checking a layout while building it, or shooting pictures for a PR. It covers scripting the headless simulator and reviewing the frames.
---

# Tour the screens

1. Write a script, one command a line. The header of `apps/porthole/host/sim.cpp` lists them all. Coordinates are
   logical pixels, 0 to 159, inside the circle of radius 80 around (80,80).
   ```text
   reset
   profile Sam 7
   app pets-club
   wait 1000
   ui
   snap home
   ```
   Use invented names. `profile` and `app` are shortcuts for staged tours only. `reset` and `--fresh` delete saves.
2. Isolate each route in a fresh simulator directory. From the repository root, replace `route.txt` with your
   script. For external assets, pass absolute paths or put them in the expected location in the new directory.
   ```bash
   make -C apps/porthole snap
   sim="$PWD/apps/porthole/build/host/snap"
   route="$PWD/route.txt"
   run=$(mktemp -d)
   mkdir -p "$run/build/host"
   (cd "$run" && "$sim" --script "$route")
   ```
   Each `snap NAME` writes `$run/build/host/NAME.bmp`. For a return visit leave through ordinary controls,
   reuse the directory with `reboot` or a fresh process and select the existing profile. Omit the reset.
3. Name captures in chronological order and use only frames from this run. For a script with `snap entry` and
   `snap outcome`, run this from the root.
   ```bash
   python3 tools/gallery.py --cols 2 "$run/sheet.png" "$run/build/host/entry.bmp" "$run/build/host/outcome.bmp"
   ```
4. Look for glyphs cut by the round edge, controls that overlap, a missing way back, and taps with no visible answer.
   `ui` prints exact boxes, text and colours; use it for sizes instead of judging by eye.

Inspect native frames as well as the sheet. For a [blind review](../game-review/SKILL.md#prepare-one-blind-sequence)
share only numbered captures. Keep the script, labels and debug output with the coordinator.

`dbg` commands jump to a state. They are fine for a picture and prove nothing about whether a kid can get there.

Playtest scenarios use a richer language that compiles to this one; the simulator does not read it directly.
