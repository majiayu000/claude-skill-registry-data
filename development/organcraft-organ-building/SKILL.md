---
name: organcraft-organ-building
description: How pipe organs work and are built - pipes, wind, windchests, actions, temperaments, voicing - and how that maps to sampling and to DIY building.
---

# How organs are built

## Pipes

- **Flue pipes** speak like a recorder: wind hits the upper lip at the mouth. Open pipes sound
  their length; stopped pipes (a cap on top) sound an octave lower and lack even harmonics.
- **Scale** is the diameter relative to length. Wide scale: flutes. Medium: principals. Narrow:
  strings. The mouth height (cut-up) and the languid's nicks shape attack and brightness.
- **Reed pipes** have a brass tongue that beats against a shallot; the resonator shapes the
  tone (conical trumpet, cylindrical cromorne, short regal). Reeds go out of tune faster than
  flues, with temperature.
- **Materials**: tin and lead alloys (spotted metal), zinc for large bass pipes, wood for flutes
  and big pedal stops.

## Wind

A blower (historically bellows pumped by hand) fills a reservoir that holds steady pressure,
measured in millimetres of water column: 60 to 90 mm for Baroque organs, 100 to 200 for romantic,
up to 250 and beyond for theatre organs and tubas. Wind that sags under full chords ("living
wind") is part of historic organ sound; good sample sets record or model it.

## Windchests and action

- **Slider chest**: one channel per key under all stops of a division; a slider per stop opens
  holes. Pipes of one key share wind; the classic Baroque chest.
- **Cone chest** (Kegellade) and **pitman chests**: one channel per stop, a valve per pipe;
  romantic and theatre organs.
- **Key action**: tracker (mechanical, the player feels the pallet open), Barker lever
  (pneumatic assist, Cavaillé-Coll), tubular pneumatic, electro-pneumatic, direct electric.
- **Stop action** is separate; combination systems store registrations.

## Divisions and layout

Main case (Hauptwerk, Grand Orgue, Great), Rückpositiv behind the player, Brustwerk, Oberwerk,
enclosed Swell (Récit), Pedal towers. Werkprinzip: each division a complete small organ.

## Temperament and pitch

Equal temperament is modern. Meantone (pure major thirds, a wolf fifth) suits pre-1700 music;
Werckmeister III and Vallotti are well-temperaments for Bach. Historic pitch ranges from A=415 to
A=465. `temperament.table` lists the cents. A sample set records the organ's real tuning; changing
temperament in software retunes the samples.

## Voicing and the room

Voicing adjusts each pipe's speech and loudness to the building. The room is part of the
instrument: Saint-Sulpice has seconds of reverberation, a chamber organ almost none. Wet samples
carry the room; dry samples need a convolution reverb.

## Building your own

The full how-to (pedalboard, swell shoe, practice console, positive and table organs, Vienna
makerspaces, MakerCraft) is in organcraft-diy-building. In short:

- A practice organ: MIDI pedalboard and two keyboards driving OrganCraft, with headphones. The
  cheapest path to playing Bach with feet.
- A small real organ: a few ranks of wooden stopped flutes are within reach of a woodworker; wind
  from a quiet blower and a small reservoir; electric valves (solenoids) driven from MIDI.
- A key robot (plunger hat) for sampling: see organcraft-recording.

Safety: blowers and solenoids run from mains power; reservoirs under weight can pinch. Use proper
enclosures, fuses and a residual current device.
