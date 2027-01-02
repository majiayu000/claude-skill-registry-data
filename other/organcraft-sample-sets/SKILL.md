---
name: organcraft-sample-sets
description: Find, judge and load organ sample sets - GrandOrgue ODFs and packages, wet and dry, RAM needs, licences, free versus commercial, and what OrganCraft can load.
---

# Sample sets

A sample set is a recording of every pipe of a real organ plus a definition file (ODF) saying
which samples make which stop on which manual.

## Formats

- **GrandOrgue ODF** (`.organ`, plain text INI) with WAV or WavPack samples. OrganCraft reads these.
- **GrandOrgue package** (`.orgue`, a zip holding one or more organs). OrganCraft reads them in place;
  `package.organs` lists the organs inside.
- **Hauptwerk** (`.Organ_Hauptwerk_xml`). Many commercial sets are encrypted with a licence
  dongle or key. OrganCraft does not read Hauptwerk definitions and will never decrypt anything.
  Some makers sell GrandOrgue ODFs for their Hauptwerk samples; the samples must be bought from them.

## What to look at

- **Wet or dry**: wet sets carry the church's reverberation (instant cathedral, but the room
  is fixed); dry or semi-dry need a reverb and suit small rooms or headphones.
- **Channels**: stereo, or surround with several microphone positions (front, rear, far).
  Surround sets multiply RAM.
- **Bit depth and rate**: 16-bit 44.1 kHz is light; 24-bit 48 kHz is better and larger.
- **Releases**: several release samples per pipe (short, medium, long) make staccato sound right.
- **RAM**: Piteå Extended is about 5 GB loaded; the Sonus Paradisi Bückeburg demo needs 32 GB
  minimum. `organ.check` reports what a set needs before playing it.

## Where to get them

`organs.catalogue` lists makers and their pages, from the GrandOrgue wiki's Sample-Sets page:
free sets (Lars Palo's Swedish organs including Piteå, Piotr Grabowski's Polish organs,
Binauralpipes, Pere Casulleras, the Maltese historic organs, Soni Musicae, Jeux d'orgues), demo
versions (MPS Orgelseite, Sonus Paradisi) and ODFs for paid sets (Virtual Pipe Organs: Caen,
Krzeszów, Menesterol). The catalogue opens the maker's page only; downloading, accepting the
licence and paying is the user's step.

Read each licence. Several free sets are Creative Commons BY-NC-SA: no commercial use, share
alike. Recordings made with a set inherit nothing automatically, but some makers ask for credit.

## Kinds of organ

- Church organs: most sets.
- Theatre organ: the South African Virtual Pipe Organ Project offers a Barton theatre organ for
  GrandOrgue.
- Carillons, harpsichords, claviorganum: several makers sample these in the same format.

## Loading in OrganCraft

1. Put the set where the user keeps them (GrandOrgue's default is `%USERPROFILE%\GrandOrgue`).
2. `package.organs` on the `.orgue`, then `organ.load` with `package.orgue::Name.organ`.
3. If loading reports problems, `organ.check` lists them per pipe (missing files, unknown
   formats). Rank-based stops currently use their first rank only, so some mixtures sound thin.

Piteå Extended (Lars Palo, CC BY-SA 2.5) is the set OrganCraft is tested with.
