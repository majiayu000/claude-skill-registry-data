---
name: video-codec
description: Hunt the macOS video demux/decode memory-corruption class — software video decoders (AppleH264SW / AppleHEVC / AV1 bundles under /System/Library/Video/Plug-Ins), CoreMedia / VideoToolbox / AVFoundation demuxers and sample parsers — reached 0-click via .mp4/.mov QuickLook MOVIE thumbnails (AudiovisualThumbnailExtension -> VTDecoderXPCService). Use when auditing video containers/codecs for OOB writes driven by an attacker syntax-element COUNT/SIZE that bounds a counted store by the parsed value instead of the destination capacity. Grounded in the confirmed AppleH264SW unbounded-count OOB write.
---

# Video codec / demux memory corruption — the 0-click movie-thumbnail surface

This surface was a BLIND SPOT: the cross-version dyld diff cannot see it, because the real software decoders ship as on-disk Mach-O **bundles** (`/System/Library/Video/Plug-Ins/AppleH264SW.bundle/Contents/MacOS/AppleH264SW`, …), NOT in the dyld_shared_cache. The old "video byte-stable / no sibling" wall was a false negative from cache-only diffing (see known-walls CORRECTION). Video decode is LIVE.

## The invariant (and the bug class)

A decoder must bound every counted write by the DESTINATION buffer's capacity, never by a count it parsed from the attacker's stream. The bug: a syntax-element count (frame/slice/list length, num_entries, count fields) drives a counted store into a fixed-size buffer with only a lower-bound (`>= 1`) check, no upper bound against capacity → heap OOB write of attacker-influenced length.

Grounded example (confirmed 0-click, AppleH264SW, arm64e thinned so fileoffset==vaddr):
```
0xe46a4  ldr w8,[x0,#0x74]      ; w8 = count parsed from the H.264 stream — NO upper bound
0xe46f8  cmp w8,#1; b.lt skip   ; ONLY a lower-bound check
0xe4708  mov x12,x10            ; dest = [x0+0x450]+0x24  (fixed buffer)
0xe470c  str w9,[x12],#4        ; counted STORE, loops w8 times, +4 each
0xe4710  add w9,w9,w1           ; written value = 0, stride, 2*stride, … (w1=[x26+0xb8])
0xe4718  b.ne 0xe470c
; caller 0xc7bc does NOT clamp [x0+0x74]
```
The faulting store `str w9,[x12],#4` with ESR WnR=1 + EXC_ARM_MTE_TAGCHECK_FAIL on M5 = a write landing on a real adjacent tagged granule = genuine controlled-ish heap OOB write, not a NULL/guard DoS.

## Derive, don't hardcode

- **Surfaces** (enumerate at runtime, never bake a list):
  - On-disk decoder bundles: `ls /System/Library/Video/Plug-Ins/*.bundle` (AppleH264SW, AppleHEVC*, AppleProRes, AV1, …) and `/System/Library/QuickTime/` legacy components. Diff two OS versions' bundles directly with `otool -tV` / `nm` (NOT `appleworm-mem diff`, which is dyld-cache only) — extract each version's Mach-O and per-function size/byte diff exactly as the cache diff does, by hand.
  - In-cache demux/sample parsers: CoreMedia, VideoToolbox, AVFoundation, MediaToolbox in the dyld cache ARE diffable with `appleworm-mem diff -images /System/Library/Frameworks/CoreMedia.framework/CoreMedia,/System/Library/Frameworks/VideoToolbox.framework/VideoToolbox,/System/Library/Frameworks/AVFoundation.framework/AVFoundation`.
- **The bug** is a counted-write whose count is an attacker syntax element. Find it by (1) diffing for a function that gained an upper-bound/clamp on a count in N, then test the unfixed sibling decoders, AND (2) structure-preserving guided fuzzing that reaches the deep decoder.

## The 0-click reach (this is what makes it Tier-A)

`.mp4`/`.mov` → QuickLook **movie** thumbnail → `AudiovisualThumbnailExtension` (responsible) → `VTDecoderXPCService` (distinct victim, parent launchd) → the SW decoder bundle. This is the Finder / Spotlight / Mail / Messages preview class = zero user interaction. The crash victim is VTDecoderXPCService / mediaserverd / AudiovisualThumbnailExtension, a DISTINCT process across a delivery boundary — that satisfies the Gate-0 boundary clause (NOT a self-inflicted harness crash).

Headless triggers (bound every call, this is a render-class surface):
- `qlmanage -t -s 512 -o <outdir> <file.mp4>` (timeout ~120s + pkill) — drives the real movie-thumbnail path.
- CPU path without GUI: `AVAssetImageGenerator copyCGImageAtTime` over the malformed asset, or a `VTDecompressionSession` fed the demuxed samples. Prefer this for guided-mutation VOLUME — it reaches the decoder without WindowServer.
- BANNED (wedge a headless box): AVPlayer/AVPlayerView playback windows, full Preview.app, GPU render.

## Method — structure-preserving guided mutation + disasm (the combo that won)

Blind byte fuzzing dies at the container/NAL parse gate (0/40 reach the decoder). The win: a mutator that keeps the MP4 box structure + H.264 NAL framing VALID and mutates only the SYNTAX-ELEMENT fields (counts, dimensions, indices, num_entries) so 39/40 inputs STILL DECODE and reach the deep parser. Steps:
1. Start from a real, minimal, decodable `.mp4` (a tiny H.264 clip). Confirm it routes to the SW decoder (`qlmanage -t` produces a thumbnail).
2. Structure-preserving mutate the syntax-element fields; keep boxes/NAL lengths self-consistent so it stays parseable.
3. Run through the CPU decode path under `${MEM} verify-gate`; watch DiagnosticReports for a DISTINCT-victim crash (VTDecoderXPCService / mediaserverd).
4. On a crash: disasm the faulting function yourself (do NOT trust a subagent verdict — ~85% fabricated). For a thinned arm64e bundle, fileoffset==vaddr at `__text` start; confirm: faulting PC is a STORE (`str`/`stp`/`strb`), ESR WnR=1; the value/count register traces to attacker bytes; the count has no upper-bound clamp in the leaf AND the caller (trace 2+ frames). Then minimize to a deterministic trigger by tracing the count to the exact syntax element.

## Gate-0 verify (decode the fault, don't assume)

- STORE at PC (`str`) + WnR=1 = write. A `ldr` at PC = OOB READ = DoS (NEG) — title accordingly (§9f).
- FAR non-zero, in mapped/tagged memory. MTE tag-fault on M5 = real adjacent-granule write. On the M2 (`FEAT_MTE=0`, §2a) reproduce the controlled neighbor overwrite (groom an adjacent object, show attacker bytes land in it).
- Distinct victim in `procName` (VTDecoderXPCService etc.), NOT your harness.
- Cross-reference the written count/value to the bytes you authored; run 3+ times with different authored counts to kill the coincidence rejection.
- Target Flag: if you can drive the OOB write to PC control, this is `commpage-user` — pursue the real in-victim capture per apple-target-flags (NO in-process/dlsym/loopback fabrication; the last two fabricated-flag rejections are a standing risk).

## Known walls (this surface)

- HEVC/H266 *dyld-cache* variants are byte-stable in the cache — but that does NOT clear the on-disk plug-in bundles; diff the bundles.
- RAW/DNG is real-sample-gated: a minimal hand-crafted DNG falls back to `format: tiff` (RawCamera needs a complete DNG structure), and the TIFF container is already fuzz-hardened. Dead on a host with no real RAW sample.
- A demux crash in your own PoC harness parsing a file it created = no boundary (Gate-0 boundary clause). Must be the QuickLook/VTDecoder distinct victim.

## Write it back

`${MEM} observe -lead <slug> -surface video-codec -strategy <demux|h264|hevc|guided-mutation> -outcome crashed -far 0x... -evidence <ips>` on a distinct-victim OOB write; `${MEM} promote -format mp4 -file <crasher>` to grow the guided corpus; `${MEM} learn -surface video-codec -claim "<what reached the decoder / which count was unbounded>" -validated` only with the runtime artifact. Link `[[project_h264_applesw_oob]]`.
