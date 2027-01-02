---
name: organcraft-recording
description: Sample a real pipe organ - permission, microphones and placement, key-pressing tiers (human, plunger hat, robot arm), takes, levels, and what OrganCraft builds today.
---

# Sampling a real organ

## Before anything

- Get written permission from the parish or owner and the organist. Agree on times (churches are
  quietest at night), access to the console, and what the recordings may be used for.
- Ask the organ builder or the organist about the tuning date; reeds drift. Record soon after a
  tuning if possible.
- Note temperature: pitch rises about 3 cents per degree Celsius for flue pipes.

## Microphones

- A matched stereo pair (spaced omnis, ORTF or AB) at the listening position gives a wet set;
  a second pair close to the case gives a drier one. More pairs mean more RAM later.
- Small-diaphragm condensers with low self-noise; organs have long quiet tails and a noisy
  microphone shows in every release.
- Record 24-bit 48 kHz or higher, gain set so the full plenum peaks around -12 dBFS.
  `capture.inputs` lists inputs and their formats; `capture.record_start` records 32-bit float WAV
  so no take clips inside the file.
- Watch for the blower: its hum is in every sample. Some sets record it alone to loop.

## The schedule

Each pipe is held for several seconds (attack, steady tone, loop) and then released into silence
long enough for the full room tail (8 to 12 seconds in a large church). `capture.plan` builds the
key schedule for a stop: first and last note, hold time, tail time, number of takes. 61 notes at 6 s
hold and 8 s tail take 14 minutes per stop per take; a 30-stop organ is a long night.

## Key-pressing tiers (capture.tiers)

1. **Human**: someone at the console presses each key when prompted. `organcraft-mcp capture`
   prompts and records one take. Built; not yet tried on a real organ.
2. **Plunger hat**: a frame resting on the manual with one soft-tipped solenoid plunger per key,
   driven by a microcontroller over a serial line (`P<n>` press, `R<n>` release, `A` all off).
   The protocol is built and tested in memory; there is no firmware and no hardware yet.
   Felt or silicone tips, current limited so the plunger cannot dent the key; power and serial
   cables away from the microphones.
3. **Robot arm** (Nori A3, saschirob): taught a few key positions, interpolating the rest. The
   keybed calibration maths is built; the robot link returns not_implemented.

A robot is quieter and more even than a person over thousands of notes, but its motors make noise
too; check a test take for clicks before recording a whole stop.

## After recording

Cut each note, find loop points in the steady part, detect the release, normalise per stop (not
per note), name files by MIDI note, and write an ODF. OrganCraft's recorder produces the raw takes;
cutting and looping are planned.

## Respect

Organs are often listed monuments. Never put weight on pipes or the case, never block stop knobs
with tape that leaves residue, and leave the console as found.
