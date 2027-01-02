---
name: organcraft-theatre-and-tonewheel
description: Theatre organs (Wurlitzer, Barton, Compton) and the Hammond tonewheel organ - how they work, how they are registered, and what OrganCraft supports today versus plans.
---

# Theatre organ and Hammond

## The theatre organ

Built from about 1910 to 1935 to accompany silent films; Robert Hope-Jones' "unit orchestra",
made famous by the Rudolph Wurlitzer Company, with Barton, Kimball, Morton, Christie and Compton
as other builders.

- **Unification**: a few ranks, each playable at many pitches (16, 8, 4, 2 2/3, 2...) and on
  every manual. A 3-manual, 10-rank Wurlitzer has well over a hundred stop tabs.
- **Ranks**: Tibia Clausa (a big stopped flute, the signature sound), Vox Humana, Tuba, Diapason,
  Strings, Kinura, Krumet, Clarinet, Saxophone, Orchestral Oboe.
- **Tremulants on almost everything**, deep and fast, high wind pressure, everything in swell
  chambers.
- **Tuned percussion** (glockenspiel, xylophone, chrysoglott, chimes) and **traps** (drums, cymbal,
  wood block, sleigh bells, bird whistle, car horn, surf).
- **Second touch**: pressing a key harder than normal adds another stop.
- Registration: "Tibias 16 8 4 with Vox 8 and trems" is the ballad sound; full Tuba and Tibias for
  marches. Accompaniment on the lower manual uses the "accompaniment" stops; the pedal is light.

### In OrganCraft

A theatre organ loads like any GrandOrgue set: the South African Virtual Pipe Organ Project's
Barton is listed in `organs.catalogue`. Unified stops and tremulants work. Second touch, traps on
separate keys and percussion with their own dampers are planned, not built. Presets are tuned for
church organs; for theatre organs set stops by hand.

## The Hammond organ

An electric organ (Laurens Hammond, 1935). The B-3 and C-3 (1955-1974) are the classic models.

- **Tonewheels**: 91 steel wheels on a motor-driven shaft, each spinning near a magnetic pickup,
  each giving one nearly sine tone. Wheels share a frequency set by gear ratios, so the tuning is
  very close to equal temperament but not exact.
- **Drawbars**: nine per manual preset, at 16', 5 1/3', 8', 4', 2 2/3', 2', 1 3/5', 1 1/3' and
  1', each from 0 to 8. Registrations are written as numbers: 888000000 is the classic jazz and
  gospel sound, 838000000 is softer, 888888888 is full organ.
- **Percussion**: a decaying 2nd or 3rd harmonic on the attack of the upper manual, single-trigger
  (only when all keys were up).
- **Key click**: the contacts click; once a flaw, now part of the sound.
- **Scanner vibrato and chorus** (V1-V3, C1-C3).
- **Leslie speaker**: rotating horn and drum, slow (chorale) and fast (tremolo), with the
  acceleration between them.
- **Preset keys**: reversed-colour keys at the bottom of each manual recall drawbar settings.

### In OrganCraft

A tonewheel voice is built in; it needs no samples. It models the 91 wheels, nine drawbars,
percussion, key click, drive and a rotary speaker. Commands: `tonewheel.mode` (on or off),
`tonewheel.drawbar`, `tonewheel.percussion`, `tonewheel.rotary`, `tonewheel.drive`,
`tonewheel.key`, `tonewheel.state`. It is on at start when no organ is loaded, and then
`midi.play`, `demo.play` and `melody.play` play on it, all voices on one keyboard. Scanner
vibrato and chorus, a second manual and pedal drawbars are not built. Say so to the user instead
of pretending.

## Wurlitzer electric organs

The Wurlitzer company also made electronic organs and the famous electric piano; those are
separate instruments from the theatre pipe organs and are not supported.
