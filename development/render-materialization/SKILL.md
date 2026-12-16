---
name: render-materialization
description: Use when attacker-controlled content parses successfully but suspected bug lives in post-parse rendering, rasterization, thumbnailing, glyph drawing, scaling, compositing, or mesh/frame materialization.
phase:
  - hypothesis-generation
  - hypothesis-validation
win_class:
  - render-materialization
entrypoint_types:
  - quicklook
  - spotlight
  - browser-renderer
  - thumbnail
  - font-render
  - video-thumbnail
trusted_fields:
  - geometry
  - transform
  - count
  - bounds
  - stride
chains_with:
  - reachability-harness-generator
  - apple-verify-memsafety
  - image-codec-overflow
  - font-parser-table-index
  - modelio-gltf-state
  - video-codec
gate_artifacts:
  - render_harness
  - distinct_victim_artifact
  - materialization_trace
target_flag_applicability: commpage-user
default_oracle: materialization-runtime-artifact
validator_roles:
  - reachability-checker
  - memsafety-checker
negative_policy_traps:
  - parse-only-coverage
  - lazy-render
  - same-process-only
  - null-deref-only
---

# Render/materialization hunting

## Invariant

A file parser accepts attacker content, but dangerous computation happens only when a consumer materializes output: pixels, anti-aliased edges, glyph bitmaps, thumbnails, composited frames, tessellated meshes, or render buffers.

A structure-preserving fuzz run that mutates only file-resident parser fields and stops at metadata parsing does not cover this class. Operands can be file-derived, caller-supplied API geometry, or a composition of both: destination width/height, row bytes, crop rect, CTM, scale factor, page box, max pixel size, colorspace, glyph transform, mesh bounds, requested thumbnail size.

## Derive-don't-hardcode

1. Start from build-to-build diffs in renderer/materializer leaves, not advisory component names or parser entrypoints. Look for repeated inline-helper fixes: NaN rejection, coordinate clamps, widened arithmetic, signed/unsigned narrowing guards, edge-count checks, row-byte caps, surface-size guards, and `CGContextDraw*` / thumbnail materialization changes.
2. Mine sibling app/vendor patches only as reach clues. A third-party update that starts strict PDF/font validation, object-stream parsing, or malformed-font risk scoring is a prompt to test the same Apple stock materialization path; it is not Apple Gate-0 evidence.
3. Treat compiler-conversion differentials as a first-class target shape. Same source-level cast can compile into different ARM64 conversion/narrowing sequences, then later bbox, stride, or delta code assumes both endpoints live in the same domain. Diff for mixed `FCVT*`, `XTN`, saturating, truncating, and manual clamp changes around fixed-point or pixel/edge math.
4. Trace the gated and ungated setup path for each leaf. A vulnerable path often depends on a context flag, antialiasing mode, software-vs-GPU route, or caller API that skips a clamp a sibling path uses.
5. Enumerate siblings by materialization stage:
   - vector: PDF/SVG/CGPath coordinates, Beziers, strokes, joins, clipping, page boxes, CTM.
   - glyph: TrueType/CFF outlines, composites, variation axes, hinting, glyph transforms, antialiasing mode.
   - image: CGImage/CIImage thumbnail, scale, crop, destination size, max pixel size, row bytes, pixel format conversion.
   - 3D: mesh vertex/index counts, bounds, transforms, material textures, UVs, normals, LOD, CPU/GPU renderer transfer buffers.
   - video: coded/display dimensions, clean aperture, sample table state, colorspace, frame scaler/compositor, thumbnail request size.
6. Use `method=caller-parameter-geometry` when the critical operand is an API parameter. Use `method=render-materialization` when the critical proof is forcing the post-parse materializer leaf itself. Use `class=render-materialization` for both so APPLEWORM does not fold work back into generic codec fuzzing.

## Gated-vs-ungated differential

For each candidate, write this table before crafting inputs:

```text
format=<pdf|svg|font|image|usdz|gltf|mov|...>
parser_accepts=<yes/no and function>
materializer_leaf=<framework:function>
operands=<field or caller parameter>
guard=<NaN clamp, range cap, overflow check, edge bound, stride cap, none>
trigger=<API or stock victim that forces materialization>
artifact=<IPS, trace, or render-buffer readback>
```

A safe path either rejects before materialization, clamps to a bounded domain, or checks size/edge products before allocation/storage. A live path accepts the file and reaches a renderer leaf where attacker-derived geometry controls an unchecked coordinate, count, stride, allocation size, or index.

## Controlling fields

Keep the container valid and mutate one materialization axis at a time:

- PDF/SVG/vector: path coordinates, cubic/quadratic handles, stroke width, line join/cap, dash arrays, clip path, winding rule, CTM, page/media/crop box, mask/filter bounds, text matrix.
- Font/glyph: contour point counts, composite glyph references, component scale/rotation, cmap-to-glyph selection, hint programs, variation deltas, glyph run transform.
- Image/thumbnail: decoded dimensions, orientation, crop, destination width/height, row bytes, bits per component, pixel format, scale factor, max pixel size.
- Mesh/3D: vertex/index buffer counts, accessor stride, primitive topology, bounds, transforms, UV/material texture dimensions, morph targets, LOD selection.
- Video/frame: coded size, display aperture, sample duration/table bounds, plane strides, chroma format, colorspace, requested thumbnail size.

If the vulnerable operand is not in the file, drive it directly in a root-cause harness, then prove a real consumer derives the same operand from attacker content.

## Trigger surface / reach

Use two stages.

1. Root-cause lab: call an Apple materialization API directly with a valid attacker file and explicit render parameters. Examples: `CGPDFPageDraw` into `CGBitmapContext`, `CGContextDrawImage`, `CTFontDrawGlyphs`, `AVAssetImageGenerator copyCGImageAtTime`, `MDLAsset` followed by SceneKit/QuickLook render, or WebKit loading SVG/HTML forcing paint/screenshot.
2. Boundary proof: drive a stock victim that renders the same bytes: QuickLook thumbnail/preview, Spotlight/mdworker, Preview, Safari/WebContent, Font Book, AVFoundation/VideoToolbox, or HydraRenderingService. The crashing or leaking process must be an Apple victim for any boundary claim.

Parser-only signals such as `CGImageSourceCreateWithURL`, `CGPDFDocumentCreateWithProvider`, `MDLAsset` construction, `mdimport` metadata, or DOM parse success are insufficient unless a trace proves the renderer leaf ran.

## Gate-0 verify

A candidate is live only with a runtime artifact:

- Crash IPS or trace shows the materializer leaf on the faulting thread in a stock root-cause Apple process.
- Trace proves the leaf ran on attacker bytes, not on a synthetic object the harness built by hand.
- FAR/register/malloc analysis distinguishes real OOB from NULL deref, huge wilderness walk, rounded malloc slack, or recoverable renderer error. Chain `apple-verify-memsafety` before naming a primitive.
- Distinct-victim proof is required before claiming QuickLook, Spotlight, browser, font, video, or 3D reach. Same-process render labs are root-cause evidence only.
- For visual corruption without crash, capture a deterministic render-buffer mismatch in the same stock victim, same OS build, and a clean valid-control input.

## Known walls

- Lazy thumbnail paths often parse metadata but skip the vulnerable full render leaf. Treat "thumbnail succeeded" as no proof until trace hits the leaf.
- File-only parser fuzzing does not cover caller-supplied or post-parse render operands. A valid PDF/font/image/mesh can parse cleanly yet only become dangerous when a stock consumer materializes pixels, glyph bitmaps, edges, thumbnails, or transfer buffers.
- Same-process CoreGraphics/CoreText/ImageIO render harness crashes are root-cause evidence only. Boundary proof still needs a distinct Apple consumer such as QuickLook, Spotlight, Preview, Safari/WebContent, Font Book, AVFoundation/VideoToolbox, or a system thumbnail/import service.
- A third-party app patch, public writeup, or external PoC is a hunt prior, not ready/duplicate/proven evidence. Re-run current-build Apple bytes and pin source/build/artifact provenance before any verdict.
- Upstream caps can make a leaf unreachable: page box clamps, max image dimension caps, glyph point limits, mesh buffer caps, or VideoToolbox dimension validation.
- GPU-only crashes are noisy. Prefer CPU/software materialization root cause, then reproduce in the stock victim if the real boundary uses GPU.
- NULL deref, recoverable render exception, or watchdog reset is normally DoS-only unless stronger primitive security boundary impact is demonstrated.
- Do not merge this class into `memory-safety-codec`; the miss pattern is specifically "parser covered, renderer not driven."

## appleworm-mem loop

Record an uncovered materialization target before mutating:

```bash
./bin/appleworm-mem observe -lead <slug> \
  -surface render-materialization \
  -strategy materialization-harness \
  -outcome parsed \
  -class render-materialization \
  -method render-materialization \
  -location "<framework>:<materializer_leaf>" \
  -coverage-key "<coverage-key>" \
  -note "parser accepted; next step is forcing <API/victim> materialization on <operands>"
```

Record a caller-parameter geometry leaf separately:

```bash
./bin/appleworm-mem observe -lead <slug> \
  -surface render-materialization \
  -strategy caller-parameter-geometry \
  -outcome crashed \
  -class render-materialization \
  -method caller-parameter-geometry \
  -location "<framework>:<leaf>" \
  -coverage-key "<coverage-key>" \
  -evidence <victim.ips> \
  -note "attacker file caused stock consumer to pass dst geometry <fields>; FAR=<far>"
```

Record hard walls with the exact gate:

```bash
./bin/appleworm-mem learn -surface render-materialization \
  -claim "<format>/<leaf> rejected before materialization by <guard>; parser-only coverage is not closure for siblings" \
  -validated
```

## Evidence anchors

- CoreGraphics CVE-2026-86950: public writeup and local 26.7 -> 26.7.1 diff showed repeated fixes in anti-aliased path/rasterization leaves (`aa_moveto`, `aa_lineto`, `aa_clip_edge`, `aa_clipping`, `aa_cubeto`, `aa_quadto`, `aa_rectat`) adding NaN checks and coordinate clamps. The exploitable shape was not a malformed table index; PDF text matrix plus composite-glyph scaling drove oversized glyph coordinates into `CGGlyphBitmapCreateWithPathAndDilation`, fixed-point conversion produced inconsistent endpoints, bbox width was under-estimated, and `aa_cache_render` wrote past the coverage buffer. Source prior pinned 2026-10-03: `califio/publications` main `1fa250dc3f622dfb28a5b47cf2f9045bf9cb6f23`, raw sha256 `c22f69c464cd9056a1f47def3e9c7992a90f8499bbdb18e12e1a39647c473f09`.
- The same writeup used WhatsApp/Kaleidoscope PDF/font validation changes as reach clues. APPLEWORM may mine sibling app patches for entrypoint hints, but must still reproduce on current Apple stock victims and must not treat third-party hardening as Apple proof.
- ImageIO CVE-2026-86869: separate dimension-product decode-buffer class already modeled by `image-codec-overflow`. Use it as contrast: parser/decode buffer coverage does not imply CoreGraphics path, glyph, mesh, video, thumbnail materialization coverage.
