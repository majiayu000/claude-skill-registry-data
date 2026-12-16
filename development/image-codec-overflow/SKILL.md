---
name: image-codec-overflow
description: Use when hunting Apple image-codec memory-corruption on a fresh macOS release. Finds dimension-product integer-overflow OOB-write bugs in ImageIO/libAppleEXR-class decoders by diffing N-1 vs N for a multiply that gained a 64-bit guard, then deriving and testing the unfixed siblings.
---

# Image-codec dimension/integer-overflow hunting

This is our strongest proven win-class. The submitted ground truth is the libAppleEXR `CompressedInterleave4` / `DecompressedLocations::CreateDecompressedLocations` heap-OOB-write: a decode-buffer size computed as a dimension product in a too-narrow width, then a copy/walk loop that writes the full (untruncated) extent. Tier-A primitive, 0-click reach. Everything below is how to reproduce that win on a new surface without hardcoding the answer.

## (1) The invariant (one line)

A decoder allocates `dest = f(width, height, channels, bytesPerChannel, tileCount, sampleSize)` where the multiply truncates or wraps in a narrower type than the copy/walk loop that subsequently fills `dest` with the full 64-bit extent, so it OOB-writes `loop_extent - alloc_size` bytes, mostly attacker-controlled (the pixel/channel bytes) with a small fixed remainder (e.g. the `0x3f800000` alpha sentinel in the EXR case).

## (2) WHERE it recurs: derive the targets, do not hardcode

Never start from a fixed codec list. Derive the surface each release from the binary, because Apple's patch chokepoint tells you both the bug and its siblings:

0. Enumerate BOTH operand sources. The surface is every exported symbol that reaches a size computation, not only the decode entry points — see (3b) for the caller-supplied-parameter half, which a decode-only harness cannot reach.
1. Cross-version diff first. Extract the same dylib from both the N-1 and N dyld caches (`ipsw dsc macho` / `ipsw dsc disass` with the FULL path, e.g. `/usr/lib/libAppleEXR.dylib`, `/System/Library/Frameworks/ImageIO.framework/ImageIO`; bare names fail). Per-function-family size-delta diff. The function that GAINED a guard in N is where Apple found a bug.
2. The fingerprint of this class in the diff: in N, a `mul`/`madd`/`lsl` that became `umull`+`umulh`+`cmp xzr,xN`+`b.ne <err>`, or gained an `adds`+`b.lo`/`b.hs <err>` carry/bound check, on a size that feeds `_malloc_type_malloc` / `_malloc_type_calloc` / `_gmallocn_typed`. In the EXR fix, the entire 26.5 dylib had exactly ONE `umulh` and it was the patch; grep for it. The DecompressedLocations fix replaced unchecked `madd x0,x23,x22,x24` with `umulh x8,x22,x23; cmp xzr,x8; b.ne <ret NULL>`.
3. Derive the siblings from the patched chokepoint, not by name. This is the whole game and it cuts both ways:
   - If the fixed function is a SHARED allocator every variant routes through (CreateDecompressedLocations is the per-channel table alloc that every `Decompress`/`CompressedInterleave*` template writes into), then ONE fix closes ALL templates, so no unfixed sibling, the family is tapped out on N. Confirm by checking the data-shape siblings share the now-guarded chokepoint.
   - If the bug-bearing function is a LEAF and its data-shape siblings each compute their own size, the siblings are candidates. Enumerate them by the size-math shape, not the name. The derivation axes:
     - tile vs scanline vs deep/multipart: per-tile or per-part dimensions decouple from the file-size and from the whole-image dimension check; that decoupling is where the unchecked product usually survives.
     - per-format: the same product appears in TIFF (`_ChopUpSingleUncompressedStrip`, `_TryChopUpUncompressedBigTiff`, `_OJPEGDecode`, `copyImageBlockSetTiles`), HEIF grid (`copyImageBlockSetTiles` tile_x*tile_y), PSD (`mergeLayers` -> `AlphaBlend<T>`), JP2 (`JP2ReadPlugin::decodeImageImp`, legacy `JP2_original::decodeJP2Prog`), PBM/PNM, GIF.
     - channel-layout variants: the EXR `convertYtoYYYA<t|j>` / `convertYAtoYYYA<t|j>` Y-only/YA paths carry their own truncating muls separate from the RGBA `CompressedInterleave4`; deriving by channel layout found 4 sibling sites the RGBA-only search missed.
   - Resolve every address by symbol at runtime on the actual host binary; do not trust a vaddr from memory or a subagent.

## (3) The attacker-controlled field

The multiply operands come from the image header the attacker authors:
- `channels` / `numChannels`, `bytesPerComponent` (EXR per-image record fields), `height`, `width`, `bitDepth`.
- tile geometry: `tileSize` (tile_x, tile_y, levelMode), `dataWindow` -> derived `numTilesX * numTilesY`, per-tile `sampleSize`.
Cross-check which header bytes flow into the operands in the disasm; the PoC must set exactly those so the product wraps/truncates while the per-row/per-tile copy loop still walks the full extent.

### (3b) Operands that are NOT in the file — caller-supplied API parameters

The header-field list above is the operand set for DECODE paths only. A size product can
just as easily be built from a **caller-supplied API parameter**, and that operand never
appears in the image bytes. A decode-only harness cannot reach it no matter how long it
runs, so a clean structure-preserving fuzz of the header fields does NOT close this class.

Ground truth: `ImageIO` `_CGImageCreateByScaling` computed its destination row stride as
`madd w8, w8, w20, w9` — `(bytesPerPixel * dstWidth) + 7`, 32-bit. `dstWidth` is an
ARGUMENT, not a header field. `IIOSubsampler` then sized the destination allocation from
the wrapped stride and `vImageHorizontalShear_ARGB16U` scaled into the undersized buffer.
The fix is the same widening shape as (4): `umull x9, w19, w8` plus
`tst x9, #0xffffffff00000000` and a carry check on the `+7`.

Enumerate these operand sources as well, per framework:
- **scale / resample / transform entry points** — destination width/height, output
  row-bytes, scale factor, crop rect.
- **thumbnail and preview generation** — max-pixel-size and target-dimension parameters
  that a consumer derives from the image and passes back in.
- **surface / buffer creation** — caller-chosen `bytesPerRow`, plane count, alignment.
- **format-conversion helpers** — destination bits-per-component and channel count, which
  are the callee's choice rather than the file's.

Derive them the same way as (2): exported symbols that take dimension-shaped parameters
and reach an allocator, not a hardcoded name list.

**Reach question before you dismiss it.** A caller-supplied operand is only a finding if
some real consumer can be driven to pass an extreme value. Trace who calls it and what
they pass: a thumbnailer that scales a caller-declared canvas, a renderer honouring an
embedded dimension, a converter sizing output from a header field. If a real consumer
derives the parameter from the file, the operand is attacker-controlled at one remove and
the class is live end-to-end.

**Harness shape.** Drive the parameter directly — do not try to reach it through the file
only. Append a fixed-size trailer carrying the parameters after the image bytes (a magic
plus little-endian `u32`s), and have the harness split it off and pass the values to the
API. This sidesteps container checksums entirely: PNG CRCs and TIFF offsets stay valid
because the trailer is outside the parsed structure. Seed the corpus with the exact
boundary values — `ceil(2^32 / bytesPerPixel)` and its neighbours — because mutation will
not guess `0x20000000` on its own.

**Container caveat.** Only formats that preserve the wide component reach the wide path:
16-bit-per-component containers (PNG, TIFF) hit the 64/128 bpp subsamplers, while formats
that quantise back to 8 bits per component (JPEG, BMP) never get there. Pick the seed
container from the bit depth the vulnerable path needs, not from what decodes fastest.

## (4) The DIFFERENTIAL: fixed vs vulnerable form

Vulnerable (truncating, N-1):
```
mul   w8,  w8, w9          ; channels*bpc, 32-bit
lsl   w28, w8, #2          ; *4
mul   w26, w28, w8         ; rowBytes*height, 32-bit TRUNCATED, wraps mod 2^32
mov   x0,  x26             ; size_t = zero-extended 32-bit truncated value
bl    _malloc_type_malloc  ; short alloc, often no NULL check
```
or the `madd x0, x23, x22, x24` allocator form with no high-bits check.

Fixed (64-bit-checked, N):
```
umull x27, w9, w8          ; 32->64
umulh x9,  x27, x8         ; high 64 bits of the product
cmp   xzr, x9              ; nonzero high = overflow
b.ne  <cold/err>           ; "too many bytes to allocate"
mul   x26, x27, x8         ; full 64-bit size
cbz   x0,  <err>           ; NULL alloc check
```
A site that still has the truncating form on N is a live candidate ON N. A site fixed on N is live only against an N-1 target (note the version gap; an N-1-only bug is lower value and must be tested on an N-1 host).

Beware the false-positive twin: a per-iteration product like `gridPoints^nInputs` (ColorSync) or a count gated by `cmp w8,#0x2000` upstream (TIFF stripsize), or a width bound to its own rowBytes by a `CGRectIntersection` invariant (the AlphaBlend "incomplete fix" that wasn't) have an upstream bound that makes the wrap unreachable. Trace 2 frames up (Gate-2 section 9) before believing the leaf.

## (5) TRIGGER SURFACE: force the leaf, pick a reach vector

Forcing the vulnerable leaf is the single most common failure. A thumbnail/lazy/sniff decode SKIPS the full-decode path that owns this bug. The PoC MUST force a full pixel decode:
```
CGImageRef img = CGImageSourceCreateImageAtIndex(src, 0, opts);
CGDataProviderRef p = CGImageGetDataProvider(img);
CFDataRef bytes = CGDataProviderCopyData(p);   // forces the pixels to materialize
```
What does NOT reach it: `CGImageSourceCreateThumbnailAtIndex` alone, `qlmanage -t`, an NSImage that only lays out, any path that stops at metadata. (Runtime-confirmed: `qlmanage -t` on the EXR trigger produced clean thumbnails; the lazy thumbnail path uses a different template than the uint32-packed full decode.) Some leaves additionally need a decode flag: the EXR RGBA template only fires when `kCGImageSourceDecodeToSDR` is in the options (set on the create call, or upstream via `setIncludeHDRGainMaps:YES`). Resolve which flag/gate your derived leaf needs from its disasm gate, then set it explicitly.

Reach vectors, by tier (verify the leaf is reachable on each before claiming it):
- BlastDoor iMessage 0-click: `IMTransferServicesController_PreviewGeneration receiveFileTransfer:` -> `IMAttachmentBlastdoor generatePreview:` -> `MessagesBlastDoorService.xpc` -> `BlastDoor.framework` `CGImageSourceCreateWithDataProvider`+`CreateImageAtIndex`. Auto-decodes with NO user interaction. CONSTRAINT: BlastDoor `CGImageSourceSetAllowableTypes` allows ONLY ~18 UTIs (heic, heif, heif-jpeg, jpeg, jpeg-ext, png, gif, tiff, bmp, webp, avci, avif, avis, mpo, mif1, msf1, jpeg-xl-codestream, jpeg-xl-container, com.apple.atx). EXR/JP2/PDF are NOT on the list, so unreachable via BlastDoor. A bug in an allowed format here = Tier-A (sandboxed-RCE-equivalent inside `blastdoor-messages`).
- Photos syndication 0-click: iMessage attachment -> CoreSpotlight -> photolibraryd `PLBackgroundJobSyndicationResourceSanitizationWorker` -> `generateThumbnails` -> `setIncludeHDRGainMaps:YES` -> SDR full-decode. This is how the EXR bug fires 0-click despite not being on the BlastDoor allowlist. Verify the single caller of the decode flag still exists on the target version (for EXR it narrowed to one import-path caller).
- QuickLook / Spotlight: `QLLoadImageAtPath`/`QLScaledImageFromImageURL` call `CGImageSourceCreateWithURL(url, nil)` with NO hint, so any format ImageIO sniffs is reachable. iMessage thumb path uses `quicklook-thumbnail-secure.sb`; Spotlight preview is 0-click; AirDrop-accept + spacebar are 1-click. QuickLookSatellite.xpc holds TCC AddressBook/Calendar/MediaLibrary. NOTE the section-5 gate: the default QL thumbnail path may be lazy and skip your leaf; confirm with a real run, do not assume reach.
- AirDrop `/Ask` FileIcon is JPEG2000-locked (hint + FailForDataNotMatchingHint), not a generic reach vector for this class.

## (6) VERIFY: Gate-0 runtime artifact, then section 9d

A finding ships ONLY with a runtime artifact (Gate-0). Disasm/vaddrs/decoded instructions are the argument, never the only attachment.
1. Build the trigger file (craft header so the product wraps), run the full-decode PoC, capture the crash IPS. The IPS must show the vulnerable function on the faulting thread (the EXR submission shows `CompressedInterleave4<uint,1,1,1,0>+452` under `Part::ReadRGBAPixels` <- `EXRReadPlugin::decodeBlockAppleEXR` <- `CGImageSourceCreateThumbnailAtIndex`/decode). Resolve the leaf symbol on YOUR host's binary.
2. Section 9d FAR check, this class lives or dies here. Read the faulting thread's FAR/registers in the IPS:
   - FAR = 0x0 -> the allocation FAILED (a too-large size request left the dest pointer NULL) and you have a NULL-deref DoS, NOT this bug. NEG. (The truncation bug is the opposite: alloc succeeds undersized.)
   - FAR at MALLOC region_end + small -> genuine OOB past an undersized chunk (the EXR fault sat exactly 1 byte past a MALLOC_LARGE region) -> controlled write, Tier-A/B.
   - FAR in unmapped wilderness, far from any region -> the loop walked off the end into a guard page; usually still DoS unless a heap groom places a target there.
   - Confirm the stored `w`-register holds an attacker-derived value (cross-reference your input pixel bytes), not a constant.
3. `malloc_size()` reality check. macOS malloc rounds to size class; a 1-byte overflow past `malloc(0xFFFF)` is in-bounds slack. Confirm `malloc_size(dest) < alloc_arg + overflow` at runtime, or the OOB is fictional.
4. Run twice in a clean env. Rule out SIP-off artifact, stale cache, by-design.

## (7) IMPACT / tier

- Standalone controlled heap-OOB-write with attacker bytes = Tier-A ($100K+). This is the realistic ceiling and what to submit.
- 0-click reach (BlastDoor/syndication/QuickLook) raises confidence but does not by itself make it Tier-S.
- Tier-S requires demonstrated code-exec past MTE/PAC. Empirically the EXR primitive hit a Tier-A ceiling: target daemons that matter (photolibraryd) run MTE-enabled and the OOB tag-faults; the in-the-wild crashes that DO fire are in non-MTE consumers (Photos.app) and land on unmapped guard, not tagged neighbors. Do NOT inflate to Tier-S without a real MTE-aware code-exec demo; a premature upgrade letter risks a standing strike.

## (8) KNOWN WALLS for this class (do not re-burn time)

- Dimension cap upstream of the multiply. EXR has a hard cap (`axr_error_image_too_large = -14`) INSIDE `axr_data_create` at the exact overflow threshold (about 2^28 for 1ch-FLOAT); it fires below every public API layer (tested 8 entry points incl. direct `dlopen`+`axr_data_create`, all REJECT). If the only way to wrap the product needs a dimension the validator already caps, the leaf is unreachable. Find the cap before crafting 84 mutants that all get rejected.
- File-size validators on scanline formats. Naive scanline-EXR's declared height is cross-checked against the offset table / file size, capping the practical product below 2^32. Tile/deep/multipart variants are the way around this (they decouple per-tile geometry from file size) but only if THEY lack the cap.
- Shared-chokepoint fixes leave no sibling. If N fixed a shared allocator, every template is closed at once (EXR interleave family, USD HdMeshUtil family are both tapped out on 26.5 for exactly this reason). Confirm shared-vs-leaf before chasing "the unfixed variant"; it may not exist.
- Lazy-decode dead paths. Notification banner, Mail attachment preview, widget refresh, default `qlmanage -t` thumbnail, all runtime-confirmed NOT to enter the EXR full-decode template. Do not re-test these for a thumbnail-skipped leaf.
- Well-fuzzed formats. TIFF, HEIF/AVIF, JPEG-XL, PixarLog were each ground for thousands of iterations with zero crashes; their parsers are hardened and byte-stable across the diff. Random fuzz is low-ROI here; the diff-derived targeted craft is the high-ROI move.
- File-metadata is policy-dead. Don't pursue metadata-extraction "bugs" as a class.
- The leaf-vs-caller trap. A truncating `mul` at a leaf is not a bug if any caller frame bounds the operand (TIFF stripsize `cmp #0x2000`, AlphaBlend's `CGRectIntersection` width<=rowBytes invariant). Trace 2+ frames up and quote the absence-of-defense before believing it.
- CoreText sbix `emjc`/emj1 `CopyEmojiImage` truncation (`ldrh` W,H @0x1834b97a8 → `mul`+`lsl #2` 32-bit @0x1834b97bc → `malloc_type_calloc`, NO `umulh` guard) is the SAME class but a STRUCTURAL NEG — do not re-burn. The truncation only fires at W*H*4 ≥ 2^32, so the dest write is ALWAYS the full ≥4GB raster (`_vImageCompressionDecode_BGRA8888` writes H*W*4, payload-independent) — there is NO (W,H) giving a small calloc + sub-page overflow, so every trigger is a ≥4GB wilderness DoS / first-granule MTE fault, never committed corruption. Plus un-triggerable: no `vImageCompressionEncode*` in the 26.5 DSC and no shipping macOS font uses emjc, so the LZFSE→vImage payload is unbuildable (Apple Color Emoji uses 'png '/'flip'). Disasm-real, submission-dead. (Only a sibling caller of `vImageCompressionDecode` with a SMALL element-size — sub-page gap — would flip it; the primary path does not.)

## appleworm-mem loop

- Before: `appleworm-mem recall` this class's siblings/walls and any `project_*exr*` / `project_*imageio*` / `project_quicklook*` / codec memory for the target framework; many sub-paths are already dead-listed (BlastDoor allowlist, QL lazy path, dimension caps, fuzzed formats). Do not re-burn them.
- After (observe): for each derived leaf, record the resolved symbol+offset, the operand source fields, whether it shares the patched chokepoint, and the runtime result (crash IPS + FAR class, or "no reach / capped / lazy-skipped").
- After (promote): a leaf with a Gate-0 runtime artifact and a non-zero FAR in a mapped chunk -> `appleworm-mem promote` the crasher. A capped/shared-chokepoint/lazy-skipped leaf -> `appleworm-mem learn` so the next run skips it.
- After (learn): if the cross-version diff method or a new reach-gate (a decode flag, a new BlastDoor allowlist entry, a new lazy-vs-full path) generalizes, write it back so the derivation in (2)/(5) improves next release.
