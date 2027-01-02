---
name: blood-sound
description: Compose, render and check music, foley, room sound and voice in Blood with blood-sound — the code-first sound studio. Use for instrument parts, drum grooves, trailer cues, seamless loops, keyboard and interface sounds, whooshes, 3D rooms, voice repair, prosody, live WebAssembly piano, loudness checks, DAW plugins (CLAP/VST3/AU/LV2), sound design in Blood.
metadata:
  version: 1.0.0
personas:
  - DEV
  - UX
triggers:
  - blood-sound
  - sound studio
  - code-first sound
  - foley blood
  - sound design blood
  - voice repair blood
  - daw plugin blood
  - صوت بلوود
tech_stack:
  - blood
---

# blood-sound

Write sound as Blood code, render it to a WAV offline, and check it from measurements and pictures.

**Never play audio on the host.** Do not call `afplay`, open the WAV in a player or start
`blood-piano`. `scripts/sounds` sets `BLOOD_SOUND_SILENT=1`. Set it yourself if you run a built
binary directly. Tell the user the WAV path so they can listen, and say plainly that you have not
heard it.

## Work in this order

Run commands from the repository root.

1. **Find what exists.** `./scripts/sounds instruments --json` lists the 209 instruments (and 16 drum kits), and
   `./scripts/sounds sfx --list --json` lists the 240 procedural SFX presets.
   `./scripts/sounds list` lists the runnable examples. Look up an API with
   `blood show sounds.Piece --docs` or `blood map 'sounds.Piece.*' --docs`.
2. **Copy the nearest example** into `examples/scores/`. The runner finds any file there with a
   `pub fn main`.
3. **Lint before rendering.** Call `Piece.lint()` or `Score.lint()` and fix every error.
4. **Render.** `./scripts/sounds render <name> target/<name>.wav`
5. **Measure.** `./scripts/sounds qa target/<name>.wav --lufs -16.5 --json`
6. **Look.** `./scripts/sounds spec target/<name>.wav target/<name>.png --lufs -16.5`, then open the PNG.
7. **Report** the path, length, loudness, true peak and anything that failed.

`./scripts/sounds check` is the full gate (pass `--skip-tests` to run guards, load, check, DAG,
lint and size checks without the test suite, plus `./scripts/sounds pkg-smoke` when changing
`package.blood`, `workspace.blood` or library capabilities). Run it once, before opening a pull
request.

## Choose an API

| You are making | Use | Time unit |
| --- | --- | --- |
| Music with instrument parts, chords and tempo changes | `Piece` | beats |
| A step groove, trailer cue, loop or sound tied to picture | `Score` | steps and nanoseconds |
| Exact gestures for one instrument | `Timeline` with `catalog_render` | seconds (`over_ms` for `ramp_param`, `ramp_key`, `recall`) |
| One of the 10 `Score` synths as a melodic part | `render_instrument_notes` | seconds |
| Keyboard, interface or movement sounds | `SfxTimeline` with a `FoleyModel` | seconds in helpers, frames in cues |
| A Standard MIDI File (Type 0/1) | `render-midi` / `render_midi_file` | MIDI ticks (optional beat-map JSON) |
| A JSON cue list of notes, drums and SFX | `render-cues` / `CueSheet` | seconds (optional `SyncReport` JSON) |

Do not mix time units by hand. `BeatClock.beat_to_s` converts beats, and `ms_to_ns` converts
milliseconds. On `Timeline`, onset times (`at_s`) are always seconds, and `touch`, `touch_all`,
`bend`, `bend_all` and `pad` durations are seconds (`over_s`), while `ramp_param`, `ramp_key` and
`recall` durations are **milliseconds** (`over_ms`). `Score` bars and beats start at 1. `Piece` bars
and beats start at 0.

`Piece` accepts 199 of the 209 catalog IDs, including all 49 playable `Synths` entries (poly, modern,
experimental and `theremin`, such as `warm_poly_pad`, `fm_tine_keys`, `tape_strings`, `gran_cloud_pad` and `analog_drum_kit`). The other 10
`Synths` entries (`analog_sub`, `reese`, `fm_pluck`, `glass`, `cinema_boom`, `braam`, `modal_wood`,
`modal_metal`, `modal_glass` and `swell`) are `Score` synths; `catalog_render` rejects them with an
error pointing to `render_instrument_notes`. `catalog_render` and `lab compose` default to
`EngineGen.Studio`; pass `--classic` (or `engine: .Classic`) for `0.1.0` A/B comparison. `Chain`
provides 130 rate-aware effects, and `plugins/` builds 130 DAW plugins (31 instruments, 99 effects;
`./scripts/sounds plugins-build`).

Read [first-piece.md](references/first-piece.md) to write a `Piece` or `Score`,
[foley-and-voice.md](references/foley-and-voice.md) for foley and speech,
[sfx-pack.md](references/sfx-pack.md) for the 240-preset SFX catalog, and
[catalog.md](references/catalog.md) for every instrument, kit and preset ID.

## Touch lanes

Four lanes shape a note after it starts. Values run from 0 to 1.

| Instruments | `Pressure` | `Speed` | `Place` |
| --- | --- | --- | --- |
| Horns and saxes | Loudness | Growl above 0.5 | Vibrato depth |
| Bowed cello, rubbed and brushed bodies | Loudness | Hand or bow speed | Vibrato depth |
| Plucked strings and basses (except `pedal_steel`, `dan_tranh`) | Palm mute | Varies | Varies |
| `dan_tranh` | Hand damping | Speed of the left-hand shake | Depth of the shake, up to 3 semitones above the string |
| `pedal_steel` | Optional volume-pedal swell (audible when omitted) | Varies | Varies |
| `tonewheel_organ` | Swell pedal | Rotary speaker, slow to fast | Not used |
| `bagpipe` | Bag squeeze around 0.5, mostly pitch | Not used | Finger vibrato depth |
| Voices (`choir_*`, `solo_singer`, `throat_singer`, `vocal_tract`) | Loudness (defaults to velocity) | Vibrato depth (fry above 0.7 on `vocal_tract`) | Vowel morph `Ah..Mm` (overtone on `throat_singer`) |

`Bright` tilts the tone everywhere. On `tonewheel_organ`, a value above 0.5 also adds upper drawbars.

- **Set `Pressure` at the note start before you ramp it.** A ramp begins from the lane's current
  value, which is 0 until you set it. A crescendo without that first point starts from silence.
- **`Pressure` means opposite things.** Raising it makes a trumpet louder and a guitar more muted.
  Call `catalog_pressure_mode(id)`: `.Breath` and `.Swell` are loudness, and `.None` means do not send it.
- In a `Piece`, `NoteCue.breath_shape` does this for one note. Above 0 it swells, below 0 it tapers.
- `HornPlayer` writes breath, articulation and vibrato for a whole phrase. Use it for solo horn lines.
- Pianos have no touch lanes worth using. Use `PianoRig` for pedal, felt and lid.
- On `tonewheel_organ`, channel 0 is the upper manual and other channels are the lower one.
- `bagpipe` ignores velocity. Hold G2 and G3 (any key below C4, or channel 1) for its drones: while they
  sound, the chanter rings through rests, and a repeated note is cut by a grace note.

## Check a render

`QaReport` lists each failed check and its limit in the text report. In JSON, read
`failed_checks` for the check names. For example, `["integrated_lufs"]` means only loudness
missed its target. A passing report has an empty array.

| Field | Expect |
| --- | --- |
| `integrated_lufs` | The target you set, within the tolerance. `qa` defaults to -16.5 (+/- 0.45); `spec` and `inspect` default to -18.0 (+/- 0.50), so pass `--lufs` to match. |
| `true_peak_dbtp` | At or below -1.8 by default |
| `click_count`, `non_finite_samples`, `clipped_samples` | 0 |
| `sub_side_db` | Low. High values mean stereo bass that will cancel in mono. |
| `seam_ok` | `true` for loops. Run `./scripts/sounds loop-verify` on them. |

A `Piece` does not master itself. Its loudness depends on your part gains and `master_gain_db`, so
measure it and adjust. A `Score` masters to the target set with `master_target`. Foley is short and
sparse, so use its peak and RMS and ignore its LUFS result.

Passing QA does not mean it sounds good. On the sheet, look for missing notes, a part that hides the
others, an abrupt ending and energy where there should be none. Compare two versions with
`./scripts/sounds diff <reference.wav> <new.wav> target/diff.png`.

## Rules that save time

- Put output under `target/`. Git ignores WAV and PNG files.
- Give every random choice a seed, and keep it fixed while you compare changes.
- Part names must be unique within a `Piece`, or its lint output is ambiguous.
- `AudioBuffer.samples` is interleaved stereo. Use `frames()`, not `samples.len()`, for its length.
- `sounds` and `sounds.verify` are `caps: []` and cannot touch the filesystem, print or read the
  environment. Use `sounds.io` (`caps: [.Fs]`) for `read_wav`, `write_wav`, `write_wav_mono`,
  `write_wav_i16`, `render_wav` and `render_loop_wav` (free functions, not `Score` methods), and
  `load_kit_dir` (moved from `KitBank.load_dir`), or encode bytes with `sounds.encode_wav_i24`.
- Do not edit `pkg/sounds/*/data/`. Those tables are generated.
- If you render at 96 kHz or 44.1 kHz, check the result at that rate. Pianos are resampled from
  48 kHz.
- Ship [THIRD-PARTY-NOTICES.md](https://github.com/anomalyco/blood-sound/blob/main/THIRD-PARTY-NOTICES.md) whenever you redistribute the
  WebAssembly module, the piano app or anything else that embeds the fitted instrument tables
  (such as `jazz_grand`), speaker-cabinet IRs or measured rooms.
