---
name: organcraft-workflow
description: Drive OrganCraft end to end - load an organ, read the console, set stops, play keys, MIDI files and demos, from the app, the CLI or MCP. Start here.
---

# OrganCraft workflow

OrganCraft is a pipe organ sampler. It loads GrandOrgue organ definitions (`.organ`, and `.orgue`
packages), plays them with low latency, plays MIDI files on them, and helps sample real organs.
Every action is a command in one catalog; the window, the CLI and the MCP server all use it.

## Two planes

- **Headless**: `organcraft-mcp mcp --automation-read-root DIR --automation-write-root DIR` runs
  its own engine and opens files only in those folders. The first `organ.load` opens the default
  audio device and every MIDI input.
- **Live**: the app runs with `--control 14134`; the same command with `--connect 14134` sends every
  call to the window, so stops move on screen while an assistant works.

Tool names are command ids with `.` replaced by `_` (`stop.set` is `stop_set`). Each tool says
whether it is read-only; changing tools should be confirmed with the user first.

## First steps

1. `craft.status`: is there an engine, which organ, which MIDI ports.
2. `organs.catalogue` with a query if no organ is installed: it lists sample sets and their
   makers' pages. OrganCraft never downloads sets itself.
3. `package.organs` on a `.orgue` file lists the organs inside with the path that loads each
   (`package.orgue::Organ.organ`).
4. `organ.load` with that path. Big sets take seconds and gigabytes; `organ.check` reads every
   pipe without sounding it and reports problems.
5. `organ.console`: manuals, stops, couplers, tremulants, enclosures, each with an index.

## Making sound

- `registration.presets`, then `registration.preview` to see what a preset would draw on this
  organ, then `registration.apply`. Or set stops one by one with `stop.set`.
- `key.play` presses one key, holds it and reports voices and peak level heard. A result with
  `silent: true` means no stop is drawn on that manual or the note is outside the compass.
- `demo.list` and `demo.play` play famous pieces with a fitting registration. The first play
  downloads the MIDI from the Mutopia Project.
- `midi.list`, `midi.play` play the user's own collection; `player.pause`, `player.tempo`,
  `player.stop` control playback. `engine.panic` releases everything.

## CLI

```
organcraft-mcp commands                 list the catalog
organcraft-mcp describe demo.play        parameters of one command
organcraft-mcp run --cmd organ.load={"path":"C:/sets/x.orgue::X.organ"} --cmd demo.play={"id":"bach-toccata-565"} --hold-seconds 60
organcraft-mcp skills list|show <name>|export <dir>
```

On Windows PowerShell 5, quotes inside JSON arguments must be written as `\"`, and an argument
with spaces is split; a `.cmd` file avoids both.

## Honest limits

- Rank-based stops play their first rank only.
- Hauptwerk definitions are not read; encrypted Hauptwerk sets will never be.
- Theatre organ extras (second touch, traps) are planned, not built.
- The arranger reads stop names; on an organ with unusual names a preset can draw too little.
  `registration.preview` shows what it chose before anything sounds.
