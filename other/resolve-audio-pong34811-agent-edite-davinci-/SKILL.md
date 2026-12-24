---
name: resolve-audio
description: Audio and Fairlight work in the DaVinci Resolve MCP. Apply when setting audio properties, syncing audio, isolating voice, generating subtitles, balancing a rough mix, or measuring loudness. Routes to the live audio tools, the file-based mix and loudness tools, and the Fairlight kernel.
version: 0.3.4
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Audio, Fairlight, Resolve]
---

# Resolve Audio / Fairlight

Thin router; depth stays in the kernel.

- **Live tool mechanics** — `docs/kernels/audio-fairlight-kernel.md` (the

  `timeline` audio/Fairlight boundary).

## Rough mix before anything else

If the ask is "make this sound balanced" rather than "route these buses", start with

`media_analysis mix_plan` (Python server, no Resolve needed). Give it the dialogue stems

and it derives the dialogue-normalisation gain, the music-bed level under it, and ducking

windows from the dialogue's own silence — then renders a premix and **measures it**, so

what you report is the loudness achieved rather than the gain arithmetic.

`dry_run` defaults to true: show the gains and the window count first. On a

full-programme standard (`ebu_r128`, `web`) a measured programme trim lands the whole mix

on target; on `ott_dialogue_gated` it deliberately does not trim, because dialogue is the

figure being graded. Flags (`loudness_off_target`, `true_peak_over`, `clipped`) come back

with remedies and are never auto-corrected — report them, do not paper over them.

## Tools

| Job | Tools |
|---|---|
| Audio on a **running** timeline | `timeline` (`probe_audio_item|track`, `safe_set_audio_properties`, `safe_auto_sync_audio`, `voice_isolation_capabilities`, `subtitle_generation_probe`, `fairlight_boundary_report`) |
| Loudness and rough mix from files, no Resolve needed | `media_analysis` (`measure_loudness`, `mix_plan`, `mix_plan_capabilities`) |

## Live: loudness contracts and the silence gate

- **Named loudness standards** live with the delivery targets, not here:

  `render(action='list_loudness_standards')` → `web`, `podcast`, `ebu_r128`,

  `atsc_a85`, `ott_dialogue_gated`. Attach one to a delivery target and compare the
  emitted `loudness_target.target` with `media_analysis measure_loudness` on the render. See the delivery

  skill for why dialogue-gated standards assert true peak only.

- **`plan_silence_ripple` calibrates its own gate.** Omit `threshold_db` and the

  threshold is measured from that clip's own dynamics (`astats` trough vs peak),

  per item, reported in `calibrations[]`. A fixed −30 dB under-detects on quiet

  location sound and over-cuts a noisy room.

- When trough and peak are not separated, no threshold distinguishes speech from

  room: the item is **kept whole** and the reason surfaced, rather than stripped

  against an unvalidated gate. A −30 dB default applied to a −33 dB programme

  reads as silent end to end and would remove the entire clip.

- Pass `threshold_db` explicitly to override; it is honoured untouched.

## Gotchas

- Timeline audio `SetProperty` (e.g. `Volume`) can return false for some

  generated item types; `AutoSyncAudio` depends on media + Resolve's sync engine.

- The public API does not expose Fairlight mix automation curves or plugin graphs,
  and bus routing has no scripting API.

- **The whole-mix preset workaround is version-gated, and it is the only write

  path there is.** Per-parameter Fairlight control does not exist at any version;

  what exists is `GetFairlightPresets` + `ApplyFairlightPresetToCurrentTimeline`,

  which apply a saved mix wholesale. Both require **Resolve 20.2.2+** and are

  absent on 19.1.3 (confirmed live). So on an older build the per-parameter gap

  is the entire story and there is no workaround to offer — check with

  `resolve_control check_version_support` before proposing one, and say the build

  is too old rather than suggesting a call that will not be there.

- The **AI Audio Assistant** (one-click auto-mix) is not scriptable on any build

  — no method exists on `Resolve`, `Project`, `Timeline` or `TimelineItem`

  (issue #128). Presets cover the repeatable-template case, never the

  content-adaptive one.

- **Batch loudness to a LUFS target (KT404 Highlights, 21.1.0.17, 2026-11-05).**
  The API has no limiter. `AudioVolume` on every item moves integrated
  loudness and peak by the same dB, so a raw live VOD that already peaks near
  0 dBTP can only be turned down. 29 of 47 clips could not reach -14 LUFS that
  way.
  - Peaks were in the source A1 itself (PLR up to 23 dB), not in the added SFX.
  - `AudioDialogueLeveler*` (clip, active timeline only) cut PLR by only
    ~2 dB. Enabling it also switches on `BackgroundReduction` and +2 dB
    `OutputGain`: set both explicitly.
  - A Main-bus limiter saved by the user did not appear in
    `GetFairlightPresets()` (still `{}`), and a DRT export carries no bus/FX
    data. There was no scripted way to copy it to other timelines.
  - What shipped: per-clip gain = `min(-14 - LUFS, -1 - truePeak)` from the
    measured test render. Log each timeline as it is applied so a rerun never
    adds the gain twice.
  - `Timeline.NormalizeAudioLevel` is clip-gain normalization, also without a
    limiter.
  - After the flat gain, the renders still peaked about +0.1 dBTP. The peaks
    came from SFX items at 0 dB on top of A1, not from A1.
    - Locate the peak windows in the render (decode with ffmpeg, 0.1 s maxima).
    - Lower only the SFX that covers each peak by `peak - ceiling + margin`.
      A1 and BGM stay untouched, so integrated loudness barely moves.
    - Keep the SFX bed below the speech ceiling from the start.
- **Read back all Dialogue Leveler fields after DRT reimport.** On Resolve 21.1.1.10 the enabled state and clip gain can survive while `AudioDialogueLevelerBackgroundReduction` and `AudioDialogueLevelerOutputGain` reset to `True` and `+2 dB`. Compare against the active source timeline, restore the intended settings on the variant (`scripts/set_dialogue_leveler.py` for its standard profile), and measure the new render.
- **Quiet raw mic recording: Dialogue Leveler first (Katy404 day 28, 21.1.0.17, 2026-11-15).**
  Opposite case to the hot VODs above. Source -29 LUFS with peaks at -5.5 dBFS: flat
  gain was capped at ~+4.5 dB, but `scripts/set_dialogue_leveler.py --apply` (reduce
  loud + lift soft, BackgroundReduction off, OutputGain 0) alone rendered -13.7 LUFS,
  LRA 3.4 LU, true peak -1.0 dBFS with SFX/BGM on top. It also lifts game sounds in
  speech-free pauses (one pause -15.9 LUFS). `OutputGain` read back 0.0 after the set
  and 2.0 on a later read (re-applied, it then held through a render at -14.0 LUFS): re-read it right before a render. Always confirm with a render. The leveler keys are
  "[Active Timeline Only]": on an inactive timeline they all read `False`; activate first.
- **SaveProject is slow on a large project.** On a ~100-timeline project in a
  Google Drive library, each activate + set + `SaveProject` took about 30-60 s.
  Windows showed Resolve as "Not responding" the whole time, but the log kept
  advancing. Check log progress before treating it as a hang or running
  `resolve_recover.py`. Do not run a second Resolve script in parallel: it
  queues behind the save and races `SetCurrentTimeline`.

Never modify/transcode/derive source media (AGENTS.md) — premixes and
measurement files go to scratch, never over source.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
