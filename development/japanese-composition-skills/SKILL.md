---
name: japanese-composition-skills
description: "Use the English-only adaptation of Japanese music-production references for J-pop melody, harmonization, 118 chord progressions, 50 modulation techniques, A-melo, B-melo, and sabi form, band arrangement, mixing, vocal production, or jazz ad lib; load only the guide matching the task."
metadata:
  author: "terry"
  version: "0.0.0+snapshot.fe52df3"
  license: "No license declared upstream; upstream README states personal study only"
  source: "https://github.com/jtydhr88/japanese-composition-skills"
  source_commit: "fe52df3f31625e911b654060130433f43b620b76"
---

# Japanese Composition Skills

A single USEAI entry skill wrapping eleven English translations of Japanese music-production techniques. The techniques were compiled upstream from nine books on composition, arrangement, melody, chords, modulation, mixing, vocals, and jazz improvisation. Each guide is stored at `references/upstream/skills/<guide>/GUIDE.md`; companion tables and reference files remain beside it.

## Usage rights

The upstream repository declares no license and its README says the material is for personal study, based on copyrighted books. This copy records a repository-owner-directed import and is not evidence that the upstream author or book authors granted redistribution or commercial-use permission. Verify permission before redistributing or using this material commercially; remove this folder if permission cannot be obtained.

## How to use this skill

1. Read only the guides needed for the task. Load a companion reference file when a guide points to it.
2. Treat the material as concrete technique options, not universal rules. Adapt songs, chord examples, and parameters to the user's brief instead of copying book examples.
3. For melody and harmony, state the key, chord scale, target tones, phrase shape, and why the technique fits the requested mood.
4. Check translated parameter values against the original recording or current software before applying them as production instructions.

## Guide index

| Guide | Use for |
| --- | --- |
| [jp-composition-basics](references/upstream/skills/jp-composition-basics/GUIDE.md) | Full songwriting workflow from drums and chords to bass and melody, basic theory, rhythm patterns, and section design. |
| [jp-melody-writing](references/upstream/skills/jp-melody-writing/GUIDE.md) | Pitch-motion dynamics, duration and rhythm, modes and pentatonic scales, motive development, phrase construction, and climax design. |
| [jp-chord-selection](references/upstream/skills/jp-chord-selection/GUIDE.md) | Harmonizing a melody from key detection through diatonic chords, cadences, non-chord tones, and seventh-chord upgrades. |
| [jp-harmony-advanced](references/upstream/skills/jp-harmony-advanced/GUIDE.md) | Slash chords, secondary dominants, two-five chains, tritone substitutions, subdominant minor, tensions, and cliché lines. |
| [jp-chord-progressions](references/upstream/skills/jp-chord-progressions/GUIDE.md) | A lookup collection of 118 staple progressions with Roman numerals, moods, and use cases. |
| [jp-modulation](references/upstream/skills/jp-modulation/GUIDE.md) | Fifty modulation techniques including dominant cushions, tritone substitution, two-five chains, diminished and augmented approaches, and parallel shifts. |
| [jp-song-structure](references/upstream/skills/jp-song-structure/GUIDE.md) | Japanese forms built from A-melo, B-melo, and sabi, including section contrast, hooks, intro design, and climaxes. |
| [jp-arrangement](references/upstream/skills/jp-arrangement/GUIDE.md) | Per-instrument MIDI programming, groove, band sound, four-on-the-floor production, Trap beatmaking, and frequency layering. |
| [jp-mixing](references/upstream/skills/jp-mixing/GUIDE.md) | Low-end strategy, saturation, sidechain behavior, vocal effects, and sound-recreation parameters across genres and classic records. |
| [jp-jazz-adlib](references/upstream/skills/jp-jazz-adlib/GUIDE.md) | Contour-first jazz improvisation: drawing melodic lines, leaps, approach notes, scale choice, and solo storytelling. |
| [jp-vocal-lyrics-production](references/upstream/skills/jp-vocal-lyrics-production/GUIDE.md) | Japanese lyric-to-melody fit, vocal recording, direction, tuning, harmony vocals, demo production, and studio workflow. |

## Limits

The upstream translations are snapshots and sometimes keep Japanese terms alongside English explanations. This USEAI copy removes non-English script and records those edits in `SOURCE.md`. Translated numeric mixing values and song examples have not been independently checked against the source books. The repository has not supplied a license or permission statement.

## Related skills

Use `composition-studio` to write and render the resulting notes, `music-composition` for broader theory and genre reasoning, `vocaler-music-skills` for lyric and production workflows, and `audio-to-midi` when analyzing a reference recording.
