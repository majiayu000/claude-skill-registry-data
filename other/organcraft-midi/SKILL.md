---
name: organcraft-midi
description: Play MIDI files on the organ - the MIDI library (import, edit, delete), Mutopia downloads, how voices are arranged onto manuals and pedal, the player, and live MIDI keyboards.
---

# MIDI in OrganCraft

## The library

Files live in `%LOCALAPPDATA%\organcraft\midi` with an `index.json` holding title, composer,
source (`mutopia`, `import`), licence and notes. Every file is parsed before it is added, so the
library never holds something the player cannot read.

- `midi.list` with an optional query (all words must match title, composer, licence, notes).
- `midi.import` with a file or a folder: every `.mid` is added; macOS `._` resource forks and
  unreadable files are skipped and listed. Imported files get the licence
  "unknown (personal use only)" unless one is given; do not share them on that basis.
- `midi.update` changes title, composer, licence or notes. Imported files are named after the
  file (8.3 names like `fugue3`), so giving them real titles is worth it.
- `midi.delete` removes the entry and its file. Ask before deleting.
- `music.download` adds a Mutopia piece; a zipped set becomes one entry per movement. A piece
  already in the library is not downloaded twice.

## How a file is arranged (midi.info, midi.play)

1. The file is read with its tempo map; every track and channel with notes is a voice, with its
   lowest, highest and mean note.
2. A voice named like a pedal part ("Pedal", "Ped.", "Bass") goes to the pedal. With no names and
   three or more voices, the lowest voice goes to the pedal if it sits low (mean below E3).
3. The other voices go to the main manual, or for `solo_reed` the top voice goes to the second
   manual (Swell, Récit, Positiv) and the rest to the main one; for `soft` all go to the Swell.
4. Notes outside a manual's compass are folded by octaves into it.
5. Two voices on the same key are counted: the key lifts when both have let go.

`midi.info` shows which manual each voice will use on the loaded organ before anything plays.
Without a preset, playback keeps the current stops, or draws the plenum when nothing is drawn.

## The player

`midi.play` (id, preset, tempo), `player.pause`, `player.tempo` (0.25 to 3.0, live),
`player.stop` (releases only the player's own keys, so someone playing along keeps theirs),
`player.status` (position, length, keys held). Timing is about 1 ms; MIDI velocity is ignored
because organ pipes do not respond to touch.

## Live keyboards

Every MIDI input is opened when the engine starts; `craft.status` lists ports and message counts.
Channels 1 to 3 play the keyboards in the order the organ definition lists them, channel 4 the pedal;
controller 11 (expression) or 7 (volume) on any channel moves every swell box. A port that stays at zero
messages while keys are pressed is the wrong port or is held open by another program.

## Good files for the organ

Files made from engraved scores (Mutopia exports from LilyPond) have clean voices and exact timing.
Files played in live on a keyboard have human timing and often one track for everything; they
play, but the arranger cannot find the pedal line by name. Orchestral files (cantatas, concertos)
put many instruments on one manual and get dense; prefer organ originals or organ arrangements.
