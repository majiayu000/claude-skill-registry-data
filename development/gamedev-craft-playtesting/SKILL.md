---
name: gamedev-craft-playtesting
description: "Build debug tools, jump-to-state starts and safe feedback reports, set up reproducible playtests or analyze area-level drop-off for a game build."
---

# Turn a playtest observation into a reproducible case

**New game.** Pick a player question, a starting state and one observable success. Give a tester a goal without explaining the intended solution. Prepare a clean profile and a fast way to repeat that segment.

**Existing game.** Start with the narrowest known failure. Record build, device class, input scheme, mode, area, relevant settings and steps. Distinguish quitting, crashing, completing, going idle and returning later. Use the location to narrow the investigation. Confirm the cause independently.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Development tools stay out of release.** Load them only in development builds, for example by dynamic import behind a build flag in a browser game. Make the release ignore debug launch parameters, such as URL flags, and mark any run that used a debug tool so it stays off leaderboards.
- **A tool registry.** Offer a few kinds, such as place, button, toggle, slider and choice, with stable ids and groups. Build tools from the game's own content lists so new content appears automatically. Registering a set again replaces it, which keeps hot reload working.
- **Cheats outside the rules.** Wrap the step function while tools are loaded and pass the events a tool caused to the view, interface and sound on the next frame, as if the rules had produced them.
- **Protect real progress.** Snapshot state before and after a tool runs. The first tool that changes state stops saving and says so. Never save a jump start. A reset to defaults keeps bindings and the current run.
- **Jump to a real state.** Set everything before the target to its finished state, or better, have a seeded bot play through and keep a real save at each checkpoint. Regenerate those saves when content changes and fail on stale ones.
- **Debug clock and overlays.** Offer pause, time scale, single fixed steps and stepping by seconds for capture, and drop queued steps if no frame is drawn for a few seconds, so the game cannot jump ahead later. Draw collision and danger overlays. Simulate delay, jitter and loss. Offer an opt-in copyable report of section time, deaths and help shown.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: every content item has a tool, and every tool run from several starts leaves state that survives serializing and loading in memory with nothing inside a wall. Then run the checks in the last section and return the change with its evidence.

## Build the minimum instrumentation

- Use local test saves, seeds or controlled scene entry only where needed. Reset temporary overrides when leaving the session. Keep debug inventories and outcomes separate from genuine progress, leaderboards and services.
- Gate development controls at build and authority boundaries. Verify the production artifact ignores development entry flags and test grants. Keep intentionally public seed sharing or accessibility settings intact.
- Offer an opt-in preview and copy action for concise notes. Include a bounded sequence of relevant state transitions, expected outcome and space for the tester's words. Exclude account IDs, chat, credentials, raw input streams and personal paths. Keep reports local unless the user has authorized collection.
- Where approved data exists, use a denominator of players who reached the area with a comparable observation window. Check alternate routes, retries and build differences. Treat censored sessions as unknown. Without data, use a short observed session and clearly state sample size.

## Recheck

Replay from a clean start and from the shortcut. If they differ, reproduce the missing history. Check reset twice, inspect the copied note and verify the release configuration. Return observations, competing explanations and the next change that could disprove one. Avoid reporting a fix based on a drop-off graph alone.
