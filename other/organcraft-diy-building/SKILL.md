---
name: organcraft-diy-building
description: Build organ hardware yourself - MIDI pedalboard, expression pedal, swell box, practice console, positive and table organs - with Vienna makerspaces and MakerCraft for the fabrication.
---

# Building your own organ hardware

From cheapest to most ambitious: a practice console that plays OrganCraft, then a real small pipe
organ. Every project here works with OrganCraft's MIDI plan: channels 1 to 3 play the keyboards in
the organ definition's order, channel 4 the pedal, controller 11 or 7 moves every swell box.

## 1. MIDI pedalboard

The single best upgrade for playing Bach: the bass line under your feet.

- **Source**: a pedalboard from a scrapped electronic or pipe organ (ask organ builders and
  parishes; they often give them away), or build one. Continental organs usually have 27 to 30
  flat, parallel pedals (C to d1 or f1); the American AGO standard is 32 notes, concave and
  radiating. A flat parallel board is far easier to build in wood.
- **Sensing**: one magnet per pedal with a reed switch or a Hall sensor under it. No contact wear,
  no bounce worth mentioning, and the magnet can be glued on without changing the pedal's feel.
- **Electronics**: a microcontroller with native USB MIDI (RP2040 boards, Teensy, ATmega32U4
  boards such as the Pro Micro). Wire the switches as a matrix with one diode per key so chords
  never ghost. Send note on and off on **channel 4**, pedal C as MIDI 36. Velocity is irrelevant:
  pipes do not respond to touch.
- **Bench**: height matters more than anything; the player must reach the pedals with heels without
  sliding. Make it adjustable.

## 2. Expression pedal (swell shoe)

A balanced pedal (rocking shoe) turning a linear potentiometer or a magnetic angle sensor. Read it
with the same microcontroller and send **controller 11** (or 7) when the value changes by more than
one step; smooth it so the shoe does not chatter. OrganCraft moves every enclosure with it.

## 3. Practice console

Two or three MIDI keyboards stacked on a frame at organ spacing (about one hand's height between
manuals), the pedalboard, the swell shoe, a bench, headphones. Set the keyboards to channels 1,
2, 3. Optional: illuminated stop tabs or touchscreen; OrganCraft's MCP server and control port
(14134) let a small panel switch stops.

## 4. Swell box for real pipes

A box around a division with shutters on one side. Shutters are slats on pivots, linked so they
open together; felt on their edges stops leaks and rattles. Thick, stiff walls (heavy plywood,
lined) make the dynamic range; thin walls leak sound. Drive the shutters mechanically from the
shoe, or with a hobby servo or stepper that follows the controller 11 value.

## 5. A positive or table organ

A **positive** (Positiv) is a small one-manual organ you can move; a **table organ** (Tischorgel)
sits on a table, often with a single rank. A good first instrument:

- **One rank of wooden stopped flute (Gedackt) 8'** over 3 to 4 octaves, perhaps a 4' flute
  later. A stopped pipe sounds about an octave below an open pipe of the same length, so the
  8' Gedackt's bottom C is roughly 4 feet long, and much shorter still if the compass starts at
  tenor C. Wood: well-seasoned pine, spruce or maple; traditional hide glue is reversible, which
  organ builders value.
- **Wind**: a quiet blower (or a hand-pumped feeder bellows for a portable one), a small reservoir
  weighted to a steady pressure. Small chamber organs speak on low pressure, roughly 50 to 70 mm
  water column; measure with a simple U-tube manometer (a bent clear hose with water).
- **Windchest**: a slider chest (one channel per key, sliders for stops) is the classic and the most
  forgiving; pallets with leather and springs under each key channel.
- **Action**: tracker (mechanical, wooden trackers and squares) for the real feel; or electric
  valves under each pipe so MIDI from OrganCraft can play it.
- **Voicing** decides whether it sounds like music: mouth height (cut-up), languid, nicking, and
  the stopper's position for pitch. Expect many hours per rank; study a real organ builder's pipes.

Buying a ready rank of used pipes and building chest, wind and case is often the faster route.

## 6. Electric action and the robot hat

- Valve magnets for pipe organs typically run on 12 to 15 V DC. Drive each from a MOSFET with a
  flyback diode; fuse the supply; keep the wiring away from audio cables.
- A MIDI decoder board (or the same microcontroller family) turns OrganCraft's note messages into
  magnet currents: OrganCraft becomes the player of a real organ.
- The **plunger hat** for sampling real organs (organcraft-recording) uses the same driver design
  with soft-tipped solenoids pressing keys from above.

## Safety

Mains power for blowers and supplies belongs in a closed, earthed enclosure with a fuse and a
residual current device. Weighted reservoirs and heavy cases pinch and fall; secure them. Solenoids
get hot when held; size them for continuous duty. Wear hearing protection when tuning loud pipes
close up.

## Where to build in Vienna

- **Happylab** (Schönngasse 15-17, 1020, Stuwerviertel): Vienna's largest makerspace, 24/7 access
  for members, laser cutters, 3D printers, CNC, wood and metal workshops. Each machine needs a
  booked safety briefing (Einschulung) first. Best for the pedalboard frame, shutters, laser-cut
  stop panels. It also runs the annual Maker Faire Vienna.
- **Metalab** (Rathausstrasse 6, 1010): Vienna's oldest hackerspace (2006), member-run, strong in
  electronics, soldering and PCBs. Best for the MIDI encoder, sensors and magnet drivers. Visit an
  open evening or a Metaday talk first.
- **Maker Austria** (Schönbrunner Strasse, Margareten, 1050): non-profit open workshop with
  pay-as-you-wish membership, wood, metal and mixed-material work. Good for the bench and case.

Bring clean files and your own material; never laser-cut PVC (it releases chlorine gas).

## MakerCraft does the fabrication side

MakerCraft (sandraschi/makercraft) is the fleet's fabrication bench: it parses and safety-lints
G-code for a 3018-class CNC and an Ender-3-class printer, previews toolpaths, monitors Klipper and
GRBL machines and brings the Bus Pirate to the electronics bench. It has its own skill on the Vienna
makerspaces. Both apps are MCP servers, so one assistant with both connected can plan a
pedalboard in OrganCraft (keys, MIDI channel, compass of the loaded organ), check the CNC job in
MakerCraft before the makerspace visit, and debug the encoder on the Bus Pirate.
