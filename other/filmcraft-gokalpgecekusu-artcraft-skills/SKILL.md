---
name: filmcraft
description: >-
  FilmCraft is an open-source, professional non-linear video editor (editing, colour grading,
  effects, captions, mixing, export) in pure Rust, mirroring Adobe Premiere Pro's workflow, for
  desktop and web. Trigger this skill whenever the user mentions FilmCraft (or ".fcproj",
  "filmcraft-cli", the FilmCraft control channel or MCP server, "window.filmcraft", a `.prfpset`
  effect preset, a Lined Script), asks what it can or cannot do, which formats it reads or
  writes, how to script or automate it, how to prepare or convert media for it, how to verify
  its exports or project files, or how to troubleshoot it — and also when they never
  name the app but describe the job: "cut this footage", "export an H.264 MP4", "bake this grade
  to a LUT", "hand an EDL/AAF to an editor". Not for motion-graphics or After Effects project
  work — that is EffectCraft's job. No `.prproj` import, plug-in hosting or upload
  destinations exist.
---

Matches FilmCraft 0.21.1.

# FilmCraft

**Start here.** FilmCraft is an end-to-end NLE — timeline/multicam editing, colour grading, effects,
titles and captions, audio mix, export — for desktop and web. It is alpha (~56 % ready for real work),
so a valid-looking file proves nothing. Routes: headless `filmcraft-cli` → stdio MCP (`filmcraft-cli mcp`)
→ tokened control channel (`filmcraft --control <port>` + `FILMCRAFT_CONTROL_TOKEN`) → GUI; the launcher
installs only `FilmCraft.app`, so `filmcraft-cli` is a separate download and is not inside the bundle.
Version: `"/Applications/FilmCraft.app/Contents/MacOS/FilmCraft" --version` should print `filmcraft 0.21.1`
(or `filmcraft-cli --version` when the CLI is on `PATH`); if it differs, the installed build wins —
re-check command ids and counts before trusting this skill. Never promise `.prproj` import, plug-in
hosting or Whisper transcription: none exist.

## Overview

FilmCraft is an open-source professional non-linear video editor written from scratch in Rust: its panels, workspaces, tools and shortcuts mirror Adobe Premiere Pro, its renderer is its own, and its codecs and containers come from the sibling craft-libs project (ffmpeg is used only as an external test oracle). The parity target is Premiere Pro 2026 (`docs/target-app-parity.md`); the project calls itself **alpha** with an estimated **~86 % feature breadth / ~56 % ready for real work** (README.md "Status"). It runs on macOS, Windows, Linux, FreeBSD and in the browser via WebAssembly (`apps/filmcraft-web`, `docs/web.md`). The engine is headless and command-driven: the egui UI (egui 0.37 with craft-ui's shared docking), `filmcraft-cli`, a JSON-lines control channel and an MCP server dispatch the same engine command ids (`crates/engine/src/commands.rs`, plus 30 modules that extend it with their own `fn commands()`). Feature labels follow ArtCraft's descriptive naming (Color Grading, Video Scopes); the historical command and serialization ids were kept.

## Capabilities

### Editing (implemented)

- Three-point editing: Source monitor In/Out → `source.insert` (`,`) / `source.overwrite` (`.`); `sequence.lift` (`;`) / `sequence.extract` (`'`) — both put the removed range on the clipboard. Trim tools and modes: ripple, roll, slip, slide, rate-stretch, razor (`timeline.razor`), Trim Monitor plus deterministic dynamic trimming (`trim.shuttle` / `trim.tick` / `trim.shuttleStop` / `trim.playAround`).
- **Slip Monitor**: while the Slip tool drags a clip, the Program monitor shows the previous clip's Out, the slipped clip's new In and Out, and the next clip's In, with source timecodes and the slip offset. The read-only query **`timeline.slipPreview {clip, delta|deltaFrames}`** returns that four-up (`previous`/`in`/`out`/`next` each with `mediaTime`, `mediaFrame`, `sourceTimecode`), the clamped `delta`, `offsetFrames`, `atLimit` and the linked clips; it changes nothing and makes no undo step (`crates/engine/src/slip.rs`, `crates/ui-egui/src/panels/slip_monitor.rs`; command in `crates/engine/src/commands.rs`).
- Add Edit (⌘K), ripple delete/close gap, nesting, markers with colour/name/duration and `markers.exportCsv`, scene edit detection, subclips, sync/merge clips, multicam source sequences with live angle switching (`multicam.selectCamera1..9`, `crates/engine/src/multicam.rs`).
- `edit.selectAll` selects clips **and** captions; Clear / Ripple Delete remove both in **one undo step**.
- `timeline.move` takes time objects `{clip, track, time}` (ticks or `{"seconds"|"frame"|"timecode"}`); a bad entry is refused by its index, never skipped.
- **Exact integer time**: 254 016 000 000 ticks per second (`crates/time/src/lib.rs`, a re-export of `craft_timeline::time`); commands accept `ticks`, `seconds`, `frame` or `timecode`.
- Undo is copy-on-write snapshots with a **200-step history limit**; History-panel pruning (`history.deleteRedoable`, `history.clear`).
- Work area bar and duplicate-frame markers (`sequence.workAreaBar`, `sequence.setWorkArea*`, `sequence.showDuplicateFrameMarkers`, `sequence.duplicateFrames`).
- Four shortcut presets (FilmCraft Default, Premiere Pro Compatible, Final Cut Pro Compatible, Avid Media Composer Compatible; `BUILTIN_PRESETS: [&str; 4]`, `crates/engine/src/shortcuts.rs`). **A chord only matches with exactly its modifiers** — synthetic `ui.key` calls must carry the chord exactly.
- **11 built-in workspaces** (`WORKSPACES: [&str; 11]`, `crates/ui-egui/src/dock.rs`): Editing, Assembly, Color, Effects, Audio, Captions and Graphics, Vertical, **Script**, Learning, Review, All Panels; **29 dockable panel kinds** (`PanelKind::ALL: [PanelKind; 29]`). Chords: `Alt+Shift+1..8` = Editing, Assembly, Color, Effects, Audio, Captions and Graphics, Learning, Review; `Alt+Shift+0` resets; Vertical / Script / All Panels have no chord (`crates/ui-egui/src/menus.rs`, `crates/ui-egui/src/panels/keyboard.rs`). Docking/floating is scriptable (`window.dockPanel`, `window.floatPanel`, `window.dockAction`).

### Lined Script

- Window ▸ Lined Script (`window.panel.Script`, workspace item **Lined Script** = the `Script` workspace, `crates/ui-egui/src/panels/script.rs`, `crates/ui-egui/src/menus.rs`). A Script is a project item (`ItemKind::Script`) that stores screenplay rows, **setups (slates)**, **takes** bound to rows (candles), **script marks** with source times, per-row colours, offscreen lines and independently positioned thumbnails (`crates/project/src/script.rs`).
- **29 `script.*` commands** (`crates/engine/src/script_commands.rs`): `script.create` / `importText` (text content, not a path; ≤4 MiB, ≤50 000 rows, ≤16 KiB a row) / `inspect`, row editing (`editLine`, `splitLine`, `mergeWithPrevious`, `insertLine`, `deleteLine`, `pasteText`, `pasteSection`, `copySection`, `setLabel` for scene/page), setups (`addSlate`, `deleteSlate`, `shiftSlate`, `moveThumbnail`), takes (`addTake`, `deleteTake`, `moveTake`, `setCoverage`, `setThumbnailTime`, `setTakeStyle`, `rebindTake`), and marks (`addMark`, `setMarkTime`, `moveMark`, `deleteMark`, `cueMark`, `cueLine`). `script.cueMark` / `script.cueLine` cue the Source monitor without editing.
- A take's source is a media clip, a resolvable subclip or a multicamera source sequence; anything else is refused (`allowed_source`). Rebinding reconnects by original source id or footage fingerprint, never by file name; relinking media that has Script marks needs explicit review (`confirmScriptSameFootage`).
- Not implemented in the Script panel (per `docs/script-window-settings.md`): font family, word-wrap toggle, pre-roll, Show Frames, take filtering, continuous interpolated playback, hold slates onscreen, white background, and most context-menu items.

### Colour, effects, motion (implemented; some effects approximate)

- **Color Grading** (effect id still `lumetri`): Basic Correction, Creative looks, RGB + hue/sat/luma curves, three-way wheels, HSL Secondary, Vignette; LUT import/export for `.cube` (1D/3D/shaper) and `.3dl`. `lumetri.exportCube {clip?, path, size=33}` bakes the clip's grade to a 3D `.cube` (2..65 lattice, Rec. 709 without wide gamut only) and names what it could not hold in `leftOut` (`crates/engine/src/color.rs`, `crates/render/src/lumetri_cube.rs`).
- **10 camera log curves** — S-Log3, V-Log, Canon Log 2/3, LogC3, LogC4, Apple Log, D-Log, F-Log and F-Log2 (`LogCurve::ALL: [LogCurve; 10]`, `crates/color/src/log.rs`).
- **93 video effects across 16 folders**; **53 audio effects**; **84 video transitions in 10 folders plus 21 Legacy** (112 `tr(` definitions, 7 Obsolete) (`crates/project/src/effect/vfx.rs` asserts 93 / 16, `crates/project/src/effect/audio.rs`, `crates/project/src/vtransition.rs`); **27 blend modes** (`BLEND_MODES`, `crates/project/src/effect.rs`; the README still says "26").
- Effect names resolve through aliases: Premiere/After Effects names, Spanish display names and the retired "Lumetri"/"Lumetri Color"/"Color Grade" labels (`resolve_effect_alias` in `crates/engine/src/commands.rs`, `find_effect_by_name` in `crates/project/src/effect.rs`). `effects.apply` appends at the end of the stack and refuses a video effect on an audio-only selection.
- Compositing: wgpu GPU compositor (Metal/Vulkan/DX12/WebGPU) with a CPU reference renderer; Push transitions are drawn on the GPU during export. **Approximate, not exact**: Warp Stabilizer is 2-D, Morph Cut has no face tracking; AI effects (Object Mask, Generative Extend) do not exist.

### Audio (implemented)

- Loudness meters to ITU-R BS.1770 / EBU R128, matching ffmpeg's `ebur128` to 0.1 LU.
- Own DSP: EQ, filters, dynamics, true-peak limiter, delay, reverb, DeNoise, DeHummer, pitch shift; keyframable, latency-compensated (`crates/audio-dsp`).
- Audio Track Mixer / Clip Mixer with faders, pan, five insert slots per track, sends, submixes, Read/Latch/Touch/Write automation; Essential Sound (Dialogue/Music/SFX/Ambience, loudness auto-match, ducking) via `essentialSound.*`.
- Audio-clock playback and voice-over recording with punch-in; a failed audio output is reopened every 2 s while playing (`apps/filmcraft/src/audio.rs`).
- **Text-to-speech**: built-in Basic Female / Basic Male formant voices always work; the **Kokoro-82M natural voices are in official packages** (feature `neural-voices`, 9 US English voices, 336 MB package downloaded on first use via `tts.downloadVoices`) and are absent from a plain `cargo build` (`packaging/macos/package.sh`, `crates/engine/src/narration.rs`).

### Titles, graphics, captions, transcripts (implemented, with build gates)

- Text engine (OpenType shaping, kerning, ligatures, bidi), Type/Shape/Pen tools, graphic clips with text/shape layers, `.fcgt` graphics templates. `.mogrt` is refused by design.
- Caption tracks in Subtitle / CEA-608 / CEA-708 / Teletext. Import and export **7 formats** — SRT, WebVTT, SCC, MCC, EBU STL, TTML, DFXP — implemented by **craft-captions** in craft-libs and re-exported; FilmCraft keeps the track mapping, creating-program name and burn-in (`crates/captions/src/lib.rs`, `crates/captions/README.md`). SCC/MCC export warns which characters it dropped; TTML/DFXP write `xml:lang`; the export dialog offers a caption track picker.
- Text-based editing: import a transcript with `transcript.set`; **`transcript.generate` needs a `whisper` build**, and official packages do not enable it.
- Interface localisation: English + **16 catalogues** (bs, cs, de, es, fr, id, it, ja, ko, pl, pt-BR, ru, sv, tr, uk, zh-CN) = **17 languages** (`crates/ui-egui/src/i18n/*.tsv`).

### Import and open (implemented — exact lists)

- Extension lists are code, not docs (`crates/media/src/lib.rs`):
  `STILL_EXTENSIONS = png jpg jpeg gif webp tif tiff bmp tga dpx exr hdr dng psd`;
  `AUDIO_EXTENSIONS = wav wave bwf aif aiff mp3 mp2 m4a aac flac ogg opus`;
  `VIDEO_EXTENSIONS = mp4 m4v mov mkv webm avi mxf mts m2ts m2t ts mpg mpeg vob mod tod m2v m1v mpv 3gp y4m apv`.
- Container openers, in order (`crates/codecs/src/lib.rs`): MP4/MOV, Matroska/WebM, MXF, Ogg, MPEG-TS/PS + MPEG-1/2 ES, APV, AVI, Y4M, standalone audio; plus a streaming `reader_openers` registry. The containers themselves (AVI/OpenDML, MPEG-2 systems, MXF, Ogg) live in **craft-media**; `crates/{isobmff,matroska,bitstream}` are re-export shims.
- **PSD opens as the flattened composite** via `craft_psd` (grayscale or RGB, 8/16 bits kept at 8, raw or PackBits rows, merged transparency unblended from white); PSB, CMYK, Lab, indexed, bitmap, duotone, 32-bit and ZIP-compressed documents are refused (`crates/media/src/still/psd.rs`). HEIF/HEIC, AI/EPS and ICO still do not open.
- Video decoded: H.264 (8-bit 4:2:0 software; High 10/4:2:2 only through OS hardware), HEVC Main/Main 10, VP8, VP9, AV1, ProRes, DNxHD/HR, MPEG-2/1, MJPEG, APV, uncompressed QuickTime. The pure-Rust decoders come from **craft-video** (`crates/codecs/src/lib.rs` builds its 11 factory table from them).
- Audio decoded: AAC-LC and HE-AAC (craft-audio, SBR included), AC-3, E-AC-3 (partial — 5.1 core), Opus, Vorbis, MP1/MP2/MP3, FLAC, ALAC, PCM. Standalone **MP3** files decode through `craft_audio::decode`; other standalone compressed audio still uses the Symphonia bootstrap (`crates/codecs/src/audio.rs`). The AAC/AC-3/MPA/Opus/FLAC decoders and the FLAC/MP3 encoders come from **craft-audio** (`Cargo.toml`).
- Stills incl. EXR (scan-line none/RLE/ZIPS/ZIP/PXR24 via `craft-exr`), DPX (`craft-dpx`), Targa (`craft-tga`), Radiance HDR (`craft-hdr`), TIFF incl. uncompressed/PackBits YCbCr (`craft-tiff`), DNG/CinemaDNG (uncompressed, lossless JPEG via `craft-raw`, and lossy JPEG Compression 34892), PSD. Image sequences: `file.importImageSequence`, CLI `probe --image-sequence`. **Uncompressed and PackBits YCbCr TIFF stills apply their Orientation tag**.
- Effect presets are importable media: `.prfpset` (Premiere XML, plain or gzip) and FilmCraft JSON preset packs, sniffed by content in `file.import`, imported through `presets.import`, and auto-scanned from `<data dir>/Effect Presets` by `presets.scan` (`crates/engine/src/prfpset.rs`).
- A file FilmCraft cannot decode still imports, and the **Unreadable badge explains why** — Apple Intermediate Codec is named instead of `Unknown` (`crates/codecs/src/lib.rs`).

### Native project format and durability (implemented)

- `.fcproj` = UTF-8 JSON with `format: "filmcraft.project"` and an explicit `schema_version` — **19** (`assert_eq!(SCHEMA_VERSION, 19)`, `crates/format/src/lib.rs`; envelope and migrations come from `craft-fcproj-format` in craft-libs). **v18** is camera raw Source Settings, defined upstream and *not implemented here*; **v19** is Script items. Every version migrates on load; newer files are refused (`TooNew`).
- **Reads are capped at 256 MiB** (`MAX_PROJECT_BYTES = 256 << 20`, `crates/format/src/lib.rs`) on decode, autosave/recovery snapshots and every project path that reads bytes (`crates/engine/src/{commands,project_tools}.rs`).
- **Video Display Format** is stored per sequence as `settings.display` (`Timecode`, `Feet + Frames 35mm`, `Feet + Frames 16mm`, `Frames`), `#[serde(default)]` so older files load as Timecode; monitors, ruler and the Timecode effect's `time_format` follow it (`crates/time/src/lib.rs`, `crates/project/src/sequence.rs`).
- Load-time hardening: embedded LUT text over 8 MiB dropped, media frame sizes validated, `next_id` raised past the largest id in use, pin chains in templates bounded (`crates/project/src/graphic_design.rs`).
- Media referenced by path (never embedded), with size + first/last-MiB fingerprints for relinking. Reads go through a guarded regular-file reader that refuses FIFOs and devices (`crates/media/src/reader.rs`).
- **A project file carries both locations of its media**: for every media or proxy path stored relative to the project, it also records the file's absolute path (`project.saved_media_paths`, a `SavedMediaPaths {media?, proxy?}` per media item — `crates/project/src/lib.rs`). Opening tries the relative and the saved path and uses the first that is an existing regular file; a directory at one path does not block the other, and both follow the same local/share rules as any stored path. **Settings ▸ Media ▸ Find media** picks the order: `media.findMedia` = `relativeFirst` (default) or `savedLocationFirst` (`crates/engine/src/doc_path.rs`, `crates/engine/src/settings/schema.rs`, `docs/project-files.md`). The field is optional (`#[serde(default)]`, omitted when empty), adds **no schema version**, and is used up on open, so a loaded project has none; a file saved by v0.21.0 has relative paths only, and a copy that lost its media needs Link Media once. The fallback is desktop-only — the web build returns before using it because its stored paths are host-given file keys.
- **Atomic saves** for projects, auto-saves, recovery snapshots and preferences; auto-save ring (default every 5 min, 20 versions) plus a crash-recovery journal ~1 s after each edit.
- Offline media never blocks opening: missing files render a "MEDIA NOT FOUND" slate; repair with `media.findMissing` / `media.relink` / `media.autoRelink` / `media.search` / `media.status`. `media.relink` takes **`confirmScriptSameFootage`** for items with Script marks (`crates/engine/src/relink.rs`). A project **saved by v0.21.1 or later** and copied alone to another folder still opens online through the saved location; a v0.21.0 file copied that way still needs relinking once.
- Proxies, ingest (copy/transcode/createProxies), Project Manager collect/consolidate; proxy output is tied to the source file and length it was made from.

### Export (implemented)

- Export formats are the `Format` enum, **22 variants** (`crates/export/src/format.rs`): H.264, HEVC, AV1, ProRes, DNxHR, APV, MJPEG, PNG/TIFF/BMP/JPEG/Targa/DPX/EXR sequences, GIF, WAV, AIFF, AAC (`.m4a` or ADTS `.aac`), MP3, FLAC, MXF OP1a, MXF OP-Atom.
- Availability is machine-dependent and queryable: `export.formats` reports `available` per format. **AV1 registers no encoder on any platform**; **HEVC has no software encoder** (VideoToolbox on macOS, NVENC on Windows).
- **45 built-in presets** ("Match Source – Adaptive High Bitrate" default), plus user presets in `<data dir>/export-presets.json` (`crates/export/src/presets.rs`).
- **Exports report how they ran**: a finished export's result carries **`encoder`** (`"NVENC"`, `"VideoToolbox"` or `"software"`; absent for audio, stills and GIF) and **`warnings`** naming a hardware-encoder decline and its reason, e.g. `hardware encoding declined (NVENC: two-pass VBR); the software H.264 encoder ran`. The CLI prints those warnings on stderr (`crates/export/src/{lib,job}.rs`, `apps/filmcraft-cli/src/main.rs`).
- **MP3 export**: the sequence mix only, from **craft-audio**'s Layer III encoder; CBR snapped to a valid rate — 32–320 kbit/s at 32/44.1/48 kHz, 8–160 kbit/s at 16/22.05/24 kHz — mono or stereo; the effective codec is MP3 whatever `audioCodec` says. **No gapless/Xing tag and no ID3**: a decoder starts with the encoder delay (`craft_audio::mp3::DELAY`, about 22 ms at 48 kHz and more at lower rates), so playback begins with that much silence (`crates/export/src/mp3_out.rs`).
- **H.264 encode profiles**: `h264Profile: "baseline|main|high|high10"` plus `h264IntraOnly`; High 10 is 10-bit 4:2:0 in MP4/MOV and MXF OP1a. HDR exports keep 10-bit precision; SDR exports render at 8 bits first.
- **APV 4:4:4 profiles carry full-resolution chroma**; 4:2:2 and 4:0:0 luma-only profiles are the same (`crates/export/src/encoders.rs`).
- Export queue as background jobs with progress/ETA/cancel, Quick Export, render previews. **Export preview** (UI-only) adds a seek bar, frame step, start/end and Play/Stop over the selected range without changing project content or settings (`crates/ui-egui/src/panels/export_mode/preview.rs`; ids `export.preview.*`).
- Ranges: `entire|inOut|workArea|custom`. Options include `sdr`, `burnCaptions`, `captionSidecar`, `alpha`, `exrCompression`, `loudnessLufs`, `hardwareEncoding`, `gpuRendering`, `maxThreads`, `apvProfile`.
- **Image sequences never write the path you give them**: `a.png` becomes `a000.png`; the result names `path` (first still), `lastPath` (last still) and `basePath`, and `filmcraft-cli export` prints "first to last" (`crates/engine/src/export_tools.rs`).
- Offline media in an export is reported, not hidden: the result lists `offlineMedia`, exit status 1 unless `--allow-offline`.

### Interchange (implemented; partly unvalidated)

- Import **and** export: CMX 3600 EDL, Final Cut Pro 7 XML (`xmeml` v4/v5), FCPXML 1.9–1.11, OpenTimelineIO JSON, AAF (Edit Protocol), OMF 2.0; ALE export only; markers CSV export only. The **EDL parser/writer, ALE and the XML/OTIO timeline model are craft-libs'** (`craft-timeline` features `xml`, `otio`); FilmCraft keeps the project mapping (`crates/interchange/src/{edl,ale,timeline_model}.rs`).
- Detection sniffs content before trusting the extension. Every importer merges as one undoable step and returns a bounded report (XML nesting, node counts, report entries, start timecodes) (`crates/interchange/src/lib.rs`).
- AAF/OMF export `bitDepth` accepts `16` or `24` and refuses anything else. EDL/OMF export **name the video tracks they cannot carry**.
- FCP7 XML, FCPXML and EDL write the **stable interchange name** of a renamed effect (`interchange_name` returns `Lumetri Color` for `lumetri`).
- **Unvalidated in the wild**: AAF/OMF have never been opened in Media Composer/Pro Tools.

### Automation surface (implemented)

- CLI `filmcraft-cli` with **13 subcommand words**: `exec`, `run`, `commands`, `describe`, `inspect`, `import`, `export`, `render`, `probe`, `bench-decode`, `mcp`, `version`, `help` (`apps/filmcraft-cli/src/main.rs`). `export --list-presets`, `--bridge`, `--project`, `--demo`, `--save`, `--save-as`, `--data-dir`, `--keep-going`, `--compact`; `--format` covers the enum and the extension guess includes `mp3`. **The CLI refuses the desktop Launcher's `--launch-profile` / `--profile-root` (exit 2)** and prints export `warnings`.
- Control channel: `filmcraft --control <port>` or `FILMCRAFT_CONTROL_PORT` — JSON-lines on 127.0.0.1, **24 methods** (`crates/ui-egui/src/control.rs`): `engine.execute`/`ui.menu.invoke`, `engine.commands`/`ui.menu.list`, `ui.inspect`, `ui.docking`, `ui.elements`, `ui.set`, `ui.panel.show`/`ui.panel.close`, `ui.click`/`ui.move`, `ui.drag`, `ui.scroll`, `ui.key`/`ui.type`, `ui.timeline.hit`/`ui.timeline.locate`, `ui.playback`, `ui.screenshot`, `ui.resize`, `ui.focus`, `app.quit`, `perf.stats`.
- **Control authentication lives in craft-libs**: the listener stays closed unless `FILMCRAFT_CONTROL_TOKEN` is exactly 64 hex characters, and every request must carry the same top-level `token` (compared in constant time by `craft-control-protocol`; `apps/filmcraft/src/control_server.rs`). Limits: 4 MiB per line, 16 connections, 120 s socket timeout, 60 s wait for a UI reply. **`ui.inspect` reports `control: {port, listening, error}`**, so a failed bind is visible even though that listener serves no requests; the bridge names a foreign server ("not a FilmCraft control server"). The documented example port is **9886**.
- MCP server on stdio, headless or via `--bridge`: **17 tools** (`#[tool(` entries in `crates/automation/src/server.rs`) + **2 resources** (`filmcraft://document`, `filmcraft://commands`). The stdio bridge is craft-jsonrpc's bounded line adapter (2 GiB cap each way).
- Web build: `window.filmcraft` exposes `request`, `execute`, `commands`, `uiInspect`, `screenshot` (`{data, pngBase64}`) plus FilmCraft's `inspect`, `info`, `files`, `readFile`, `importFiles`, `importUrl`, `openProject` (`apps/filmcraft-web/src/api.rs`).
- **Command registry: 748 ids**, plus **236 UI-only ids** (`uic!`) that the CLI and `command_list` do not expose. Enumerate the real registry with `filmcraft-cli commands --json` or MCP `command_list`, and never invent an id from a source scan: a scan of `cmd!`/`query!`/`spec("…")` misses ids declared through per-module helper functions (`query`/`q`/`cmd`) and id macros (`label_cmd!`, `align_cmd!`, `camera_keys!`).
- **Named targets are declared**: a command's parameter doc names the keys it reads (`"clips":[id]`, `"clip":id`, `"items":[id]`, `"item":id`), `CommandSpec.named` carries them, and a differential test enforces that a documented key is actually read (`crates/engine/src/commands.rs`, `crates/engine/src/named_targets_tests.rs`). Naming targets leaves the selection alone; a target that does not exist is an error.

## Known limitations and not-implemented

Do not assign these to FilmCraft; they are absent from the code or gated off in releases.

- **`.prproj` cannot be opened or written.** Premiere work comes in through FCP7 XML, AAF, OTIO — or, for effect presets only, `.prfpset`.
- **No plug-in hosting**: no VST3/Audio Units, OpenFX, UXP or Adobe plug-in APIs.
- **Delivery codecs**: H.264 (up to High 10 / High 10 Intra software, 8- or 10-bit 4:2:0), ProRes, DNxHR, APV, MJPEG, MP3 (CBR only), FLAC/AAC audio. **H.264 High 4:2:2, High 4:4:4 Predictive and lossless H.264 do not exist**; HEVC needs hardware; **AV1 has no encoder anywhere**; no MPEG-2/DVD/Blu-ray/DCP, no WMV/FLV writes, no interlaced encoding. MP3 has no VBR, Xing/LAME gapless tag, ID3 metadata or short-block switching.
- **Camera RAW is DNG only**: no R3D, ARRIRAW, Sony RAW/X-OCN, Canon RAW, BRAW, ProRes RAW, JPEG 2000/XS MXF. DNG **raw development settings** (white balance, exposure, demosaic quality, reduced-resolution target, opcodes) exist only as a crate API (`ProcessOptions` in `crates/dng/src/options.rs`); **schema v18 is reserved for them upstream and this build does not implement them** — import always develops at the file's as-shot settings.
- **10-bit / 4:2:2 camera H.264 and HEVC decode only through OS hardware** — High 10 support is *encode*.
- **Stills that will not open**: HEIF/HEIC, AI/EPS, ICO, PSB, CMYK/Lab/indexed/32-bit/ZIP-compressed PSD. **PSD does open** as the flattened composite. EXR is scan-line only; PIZ/B44/DWA, tiled, deep and multi-part EXR are refused.
- **No caption codecs embedded in the video stream** — burn-in and sidecar export only.
- **One project at a time.** Sequences open in Timeline tabs; there are no Productions.
- **Saved media locations exist only in files written by v0.21.1 or later.** A v0.21.0 `.fcproj` copied away from its media opens offline and needs Link Media once; saving it again at v0.21.1 stores both locations. The saved absolute path is a fallback, not a copy — media is still never embedded.
- **Speech to text is off in official builds** (`transcript.generate` says so); import a transcript with `transcript.set`. **Kokoro natural TTS voices are on in official packages** (downloaded on first use) and missing only from a plain `cargo build`.
- **Export destinations beyond "Media File" do not exist.** The code registers exactly one, `export.destination.mediaFile`.
- **External video output is a stored preference only.** **Enable External Video Output** (`playback.enableTransmit`) stores a toggle with nothing behind it (`crates/engine/src/settings/schema.rs`).
- **AI features are minimal**: no Object Mask, Generative Extend, media-intelligence search, caption translation, model-based Enhance Speech or auto colour.
- **Lined Script is partial** — no font family, word-wrap toggle, pre-roll, Show Frames, take filtering, continuous interpolated playback or white canvas; see `docs/script-window-settings.md` for the exact pending list.
- **UI/UX gaps**: Productions, the Search panel, Effects-panel custom bins, inline caption/transcript segment editing and source transcripts remain. `docs/ui-parity.md` and `docs/gaps.md` have repeatedly lagged the code.
- **Windows and Linux are far less tested than macOS**; **the web app shell is incomplete**; FreeBSD aarch64 is not in the release.
- **Performance**: colour grading, keys and export rendering run on the CPU; GPU compositing is partial (Push transitions export on the GPU).
- **Container, codec and other shared behaviour lives in craft-libs**: everything craft-libs owns (see Overview) is a pinned dependency, not readable in this repo.
- **Known doc drift (trust the code)**: README "26 blend modes" (code 27), "around 30 transitions" (code 84 + 21 Legacy), the README layer table and `docs/architecture.md` still list deleted crates (`dnx`, `h264enc`, `apv`, `av1`, `mpeg2v`, …); `docs/roadmap.md` M6 still says "24 built-in presets" (code 45); `file.exportMedia`'s `audioCodec` doc omits `mp3`.

## How to operate

**Launch (macOS).** `open -a FilmCraft` or `open -a FilmCraft cut.fcproj`. A `.fcproj` argument opens as a project; any other file is imported as media. Binary: `FilmCraft.app/Contents/MacOS/FilmCraft`; app id `ai.storyteller.filmcraft`, documents UTI `ai.storyteller.filmcraft.project`, minimum macOS 11.0.

**Desktop flags** (from the `USAGE` string; an unknown option is an error, not a file name):

```
filmcraft [options] [project.fcproj | media files...]
  --control <port>      localhost JSON-lines control server   (FILMCRAFT_CONTROL_PORT;
                        also needs FILMCRAFT_CONTROL_TOKEN, 64 hex chars)
  --control-input-only  accept widget input only from the control server (needs --control;
                        exits with an error if the server cannot start)
  --demo | --empty      demo project or empty project
  --recover | --no-recover
  --data-dir <dir>      auto-save, crash recovery and logs    (FILMCRAFT_DATA_DIR)
  --graphics <mode>     default | dx12 (Windows) | low-power (Linux) | software (Windows, Linux)
  --version             print version   -h/--help  print help
```

Started with `--control`, the app opens without stealing focus. Cmd+Q routes through `app.quit` so unsaved changes prompt. A **Launcher nightly profile** adds `--launch-profile nightly-v1 --profile-root <dir>`; a stable build refuses a nightly profile and a nightly build refuses to start without one, and the data dir then moves under `~/Library/Application Support/ArtCraftLauncher/nightly/profiles/filmcraft` (`apps/filmcraft/src/{launch_profile,build_flavor,profile_root}.rs`).

**Data directory (macOS):** `~/Library/Application Support/FilmCraft` — preferences.json, Auto-Save/, Recovery/, Logs/filmcraft.log, Media Cache/, workspaces.json, `Effect Presets/` (scanned `.prfpset`/`.json` packs), presets.json, user export presets. A **screenshot requested without a path** goes to an owner-only `FilmCraft-<nonce>` folder under the system temp dir (`private_temp_dir`) and the reply names the file; the session log and voice-over recordings fall back to that private folder only when no data directory is configured.

### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `FilmCraft.app`; it does not put `filmcraft-cli` on your `PATH`. It ships **no** CLI binary inside the bundle — `Contents/MacOS` holds only `FilmCraft` — so a launcher-only install has no `filmcraft-cli` at all. The CLI is published on the app's GitHub release, **`filmcraft-cli-0.21.1-macos-universal.zip` (103 238 382 bytes, 98.5 MB)**, so `filmcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v filmcraft-cli`. If it answers, `filmcraft-cli --version` must report **0.21.1**. A different version means the CLI has drifted from this skill: re-check ids with `filmcraft-cli commands` before trusting them.
2. **Bundle copy** — skip it: `find "/Applications/FilmCraft.app" -name 'filmcraft-cli'` finds nothing, so go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.21.1
REL="https://github.com/storytold/filmcraft/releases/download/v$APP_VER"
ASSET="filmcraft-cli-$APP_VER-macos-universal.zip"
EXPECTED_SHA="97580c16a9ec5f45ca2748fd5d59d689317f947a4776b17a7e236401db877b75"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/filmcraft-cli" && cd "$HOME/Downloads/filmcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ "$expected" = "$actual" ] && [ "$actual" = "$EXPECTED_SHA" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "filmcraft-cli-$APP_VER-macos-universal/filmcraft-cli" "$HOME/.local/bin/filmcraft-cli"
"$HOME/.local/bin/filmcraft-cli" --version     # filmcraft-cli 0.21.1
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"`.

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `filmcraft-cli` of a different version without telling the user. Building from source (`cargo install --path apps/filmcraft-cli --locked`) is a developer path only.

**Control channel with authentication.** Both the desktop and any bridge/raw client must share one token in the environment; without it the desktop never listens:

```sh
export FILMCRAFT_CONTROL_TOKEN="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
filmcraft --control 9886 &
filmcraft-cli mcp --bridge 127.0.0.1:9886      # inherits the token; adds "token" to every line
python3 - <<'PY'
import json, os, socket
s = socket.create_connection(("127.0.0.1", 9886)); f = s.makefile("rw")
f.write(json.dumps({"id":1, "token": os.environ["FILMCRAFT_CONTROL_TOKEN"],
                    "method":"engine.execute", "params":{"command":"sequence.addEdit","params":{"seconds":3}}})+"\n"); f.flush()
print(f.readline())
PY
```

Do not put the token in arguments, logs, or a checked-in `.mcp.json`. If the listener could not start (port in use, bad token), `ui.inspect` reports `control.error`; a bridge that reaches another program's server says "not a FilmCraft control server". Limits: 4 MiB per line, 16 concurrent connections, 120 s socket timeout, 60 s wait for a UI reply. `ui.click` takes `count` 0–10 and `ui.drag` `steps` 0–1024. `ui.key` needs the chord's modifiers exactly.

**Reference reads.** Before writing a CLI, MCP or control-channel invocation or guessing an id, read `references/cli-and-protocol.md` (every flag, control method, MCP tool, command-family list and build step). Before promising that FilmCraft reads or writes a format, read `references/formats.md` (authoritative codec, container, still, caption and interchange tables). CLI shape:

```sh
filmcraft-cli commands razor                    # find command ids
filmcraft-cli describe timeline.razor           # one command: menu, shortcut, params, enabled now
filmcraft-cli --demo inspect sequence           # project/sequence as JSON, no window
filmcraft-cli --project cut.fcproj --save exec timeline.razor seconds=3.5
filmcraft-cli --project cut.fcproj --save import a.mov a.wav presets.prfpset
filmcraft-cli --project cut.fcproj export out.mp4 --preset "YouTube 1080p Full HD" --start 0 --end 10
filmcraft-cli --project cut.fcproj export mix.mp3 --preset "MP3 48 kHz 320 kbps"
filmcraft-cli export --list-presets prores
filmcraft-cli --project cut.fcproj render --seconds 2.5 --out frame.png
filmcraft-cli --bridge 127.0.0.1:9886 exec window.workspace.color   # needs FILMCRAFT_CONTROL_TOKEN
filmcraft-cli mcp --demo                                            # MCP on stdio, headless
```

Values parse as JSON when they can, else strings; dotted keys nest (capped at 64 levels). Exit status: 0 success, 1 a command failed or offline media was drawn without `--allow-offline`, 2 usage error.

**Document model.** One project per running app; sequences are the timelines and open in Timeline tabs. Panels dock/float on craft-ui's shared docking; 29 panel kinds; 11 built-in workspaces plus your own saved layouts. Script items are project items, not sequences.

**Moving a project and its media.** A saved project records, beside each media/proxy path it stores relative, that file's absolute location (`project.saved_media_paths`). Copy the `.fcproj` alone into another folder and it still opens online, and saving it there keeps working when it is copied again. Settings ▸ Media ▸ Find media decides which path wins when both name a file — `prefs.set {"key":"media.findMedia","value":"relativeFirst"}` (default: the copy beside the project) or `"savedLocationFirst"` (the original). Files saved before v0.21.1 carry only relative paths: relink once and save to gain the fallback.

**Core workflow.** Import media (⌘I or `file.import`) → build a sequence (`file.newSequence` / `file.newSequenceFromClip`, optional `bin`) → edit on the timeline → save `.fcproj` (⌘S; `file.save` / `file.saveAs` ⇧⌘S / `file.saveCopy` ⌥⌘S) → export (`File ▸ Export ▸ Media…`, `file.exportMedia`, or `export.quick`). Keys: `Cmd+Z`/`Cmd+Shift+Z` undo/redo, `Cmd+K` Add Edit, `Cmd+S` save, `Cmd+O` open, `Cmd+I` import, `Alt+Shift+1..8` workspaces (`Alt+Shift+0` reset), `Alt+[` / `Alt+]` work area In/Out.

**Script workflow.** `script.importText {name, text, bin?}` turns pasted screenplay text into rows; `script.addTake {item, source, startLine, endLine}` binds a media clip across a row range; `script.addMark {item, take, line, sourceTime}` pins a source frame to a row; `script.cueMark` / `script.cueLine` cue the Source monitor. Rows carry scene/page labels (`script.setLabel`), takes carry colours and offscreen rows (`script.setTakeStyle`), setups move horizontally (`script.shiftSlate`).

**Time and display.** Ticks everywhere: 254 016 000 000 per second. Commands accept `ticks`, `seconds`, `frame` or `timecode`. A sequence's **Video Display Format** changes how the monitors and ruler show time — `sequence.settings {videoDisplay: "feet35"|"feet16"|"frames"|"timecode"}`; it is presentation only.

**Work area.** Show it with `sequence.workAreaBar`, set in/out with `sequence.setWorkAreaIn`/`Out` or both with `sequence.setWorkArea {start,end}`; `range: "workArea"` then works. `export.resolve` errors until one exists.

**Effect presets.** `presets.list` / `save` / `apply` / `delete` / `rename` / `export` / `import` / `scan`. Drop `.prfpset` or FilmCraft `.json` packs into `<data dir>/Effect Presets` and run `presets.scan`; `file.import` also accepts them (`crates/engine/src/presets.rs`).

## Working with an AI agent

Legitimate and effective:

- **Headless round trips** with `filmcraft-cli` (no window, no GUI state): import → edit via `exec`/`run` → `export` → verify. `run script.jsonl` takes one `{"id","params"}` per line and stops at the first failure unless `--keep-going`.
- **Drive the live app** through a tokened `--control <port>` or `filmcraft-cli mcp --bridge`: run commands, inspect `ui.elements` for automation ids, click/drag/type, screenshot, then `edit.undo` if wrong. Pass the token through the environment of both processes.
- **Enumerate before you guess**: never invent command ids, parameter names or shortcuts. `commands`, `describe <id>` and `command_list` are authoritative. A parameter doc that shows `"clips":[id]`/`"clip":id` means you may name targets instead of selecting them.
- **Build a lined script from a screenplay**: `script.importText` (content, not a path) → `script.addTake` per setup → `script.addMark` per shot → `script.setLabel` for scene/page. Inspect with `script.inspect`; the whole item round-trips through `.fcproj` (schema 19).
- **Preview a slip without editing**: `timeline.slipPreview {clip, deltaFrames}` gives the four frames and the clamped offset; apply with `timeline.slip`.
- **Check how an export ran**: read `encoder` and `warnings`, not just `path`. Hardware encoding is requested with `hardwareEncoding: "auto"` but never promised.
- **Use the current labels, expect the old ones**: Color Grading, Video Scopes, Lined Script are displayed; `lumetri.*`, `lumetri`, `PanelKind::LumetriColor`, `Lumetri Presets` and the `Script` panel (variant `PanelKind::Script`) are unchanged ids.
- **Bake a grade for another app**: `lumetri.exportCube {clip?, path, size=33}` returns the `.cube` path and a `leftOut` list.
- **Prepare and convert inputs**: generate test media with ffmpeg (allowed as an external oracle); convert unsupported sources into what FilmCraft reads; hand over Premiere effect presets as `.prfpset`. PSD is usable as a still (flattened composite).
- **Interpret and repair project files**: `.fcproj` is documented JSON with a migration chain and atomic writes. Repair by relinking media through commands, not by editing paths while the app has the project open. If a relink touches an item with Script marks, review and pass `confirmScriptSameFootage: true` (or rebind the take).
- **Expect a relocated project to find its own media**: a project records the saved location beside every relative media/proxy path. You may read `project.saved_media_paths` to see why a file resolved where it did, but do not hand-edit it — stale entries can point at the old file. Repair with `media.relink`/`media.linkMedia`; choose which location wins with `prefs.set {"key":"media.findMedia","value":"relativeFirst"|"savedLocationFirst"}`.
- **Verify exports outside the app**: `ffprobe`/`ffmpeg -i` for streams, duration, frame count, A/V sync; check exit status, `encoder`, `warnings`, `offlineMedia`, and the returned paths. For stills read `path` **and** `lastPath`/`basePath`. For MP3 expect the decoder delay and no gapless metadata.
- **Follow background exports correctly**: local `file.exportMedia` blocks unless `wait:false`; with the bridge, without `wait`, use the returned `poll: "jobs.list"` / `cancel: "jobs.cancel"` hints. Do not pass `wait:false` to a one-shot local CLI process unless you keep it alive.
- **Batch production**: `export.queue.add … start=true wait=true`; `jobs.list` for progress/ETA; `jobs.cancel` to stop. A cancellation removes only this export's files, including numbered stills up to its `lastPath`.
- **Find repeated frames before trimming**: `sequence.duplicateFrames` skips stills, generators, nests, graphics, adjustment layers, frame holds and keyframed Time Remapping, so an empty result is not proof.

Must not attempt:

- Do not assume `.prproj`, Premiere projects, plug-ins, upload destinations, Whisper transcription, MP3 VBR/gapless or DNG raw controls exist. `.prfpset` presets are the only Premiere document FilmCraft reads.
- Do not start the control server without a token, or reuse one token across machines/sessions in a shared file; the listener refuses to start otherwise.
- Do not drive the GUI blind: read `ui.elements`/`ui.inspect` before clicking by id, and screenshot to confirm. A synthetic key chord must carry exactly the modifiers the chord names.
- Do not hand-edit a `.fcproj` to look like a newer schema or copy a `schema_version` forward, and do not expect `videoDisplay` to change stored times.
- Do not start `filmcraft-cli` with the desktop Launcher's `--launch-profile`/`--profile-root`; it exits 2.
- Do not expect the headless MCP server to be sandboxed: there are no confinement flags.
- Do not use Adobe artwork or commit screenshots of other applications when producing documentation assets (repo rule `AGENTS.md` §1).

## Verification protocol

FilmCraft is alpha and estimates itself "~56% ready for real work". Assume a step can silently produce a
wrong-but-valid file.

1. **Installed version first.** `"/Applications/FilmCraft.app/Contents/MacOS/FilmCraft" --version` must
   print `filmcraft 0.21.1` (the executable name is `CFBundleExecutable`; on a normal install it is
   `FilmCraft`). If it prints another version, the installed app wins: run `filmcraft-cli commands --json`
   once the CLI is installed (`command -v filmcraft-cli`; it is not in the bundle) and recount the control
   methods and MCP tools before trusting this skill's ids or numbers, then note the build you tested.
2. **Throwaway round trip.** New project → import one clip → place it → export → `ffprobe` the output →
   reopen the project in a second process and compare `inspect`. Headless: `filmcraft-cli --project
   scratch.fcproj --save import clip.mov`, an edit through `exec`/`run`, then `export out.mp4 --preset …`;
   the same steps in the GUI are GUI-only (File ▸ Import, drag to timeline, File ▸ Export ▸ Media…).
3. **Never trust a silent export.** Read the exit status, the result's `encoder` (`"NVENC"`,
   `"VideoToolbox"` or `"software"`), its `warnings`, the `offlineMedia` list and the paths it names; for
   stills read `path`, `lastPath` and `basePath`; for MP3 expect the encoder delay and no gapless tag. The
   CLI prints export warnings on stderr. Auto-save and the recovery journal are safety nets, not backups —
   `file.saveAs` / `file.saveCopy` before risky operations.
4. **Read the output as media, not as a file.** `ffprobe -show_streams -show_format out.mp4` (external
   oracle): check duration, frame count, frame rate, audio channels, a couple of decoded frames and the
   pix_fmt/profile actually written — a 10-bit H.264 delivery must not come back 8-bit.
5. **Test schema and relocation.** A project is schema **19**; a newer build's file is refused by an older
   one, and a pre-v19 build refuses Script items rather than opening them. Copy a saved `.fcproj` alone
   into an empty folder and `filmcraft-cli --project copy.fcproj inspect project`: a file saved by this
   build reports no missing media and resolves to the saved location, while a v0.21.0 file is offline by
   design and needs Link Media once. The saved-media-path field is optional and adds no schema version,
   so a v0.21.1 file still opens in v0.21.0 and loses only the fallback; update the app only between
   projects. `media.findMedia` decides which location wins when both exist.
6. **Check the display format before comparing timecodes.** Feet + Frames shows `F+FF` while commands take
   ticks, seconds, frames or timecode; read `sequence.inspect` first. When a parity doc or the README
   disagrees with the code (README "26" blend modes, roadmap "24" presets), the code wins.
