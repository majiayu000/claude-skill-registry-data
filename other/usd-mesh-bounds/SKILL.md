---
name: usd-mesh-bounds
description: Hunt the USD/ModelIO mesh-tessellation and crate-parser class in libusd_ms.dylib. Use when auditing .usd/.usdc/.usda/.usdz (or ModelIO MDLAsset / QuickLook 3D thumbnails) for OOB writes driven by faceVertexCounts/faceVertexIndices desync, or crate token/section-count uninit reads. Teaches deriving the sibling un-bounded index/tessellation routines (not a fixed list), the 26.4.1->26.5 differential, the ModelIO CPU trigger that reaches the leaf without wedging the headless host, the GATE-0 runtime artifact, and the known walls (happly PLY value-init, NULL-deref-from-failed-resize).
---

# USD mesh / crate parser bounds hunting (libusd_ms.dylib)

## Invariant (one line)

A USD mesh tessellation/adjacency routine must size its output index buffer from the *same* topology arithmetic it uses to drive the write cursor; when the buffer is sized by one count (caller's triangle/quad estimate) and the write loop is driven by a *different* attacker count (`sum(faceVertexCounts)` vs real `faceVertexIndices.size`/`points.size`), the cursor walks past the buffer and writes attacker-chosen `int32`s OOB. The crate reader has the analogous invariant: the decompressed-token walker must bound on the *actual* decompressed length, never the *declared* `uncompressedSize`.

This is Apple's internal Pixar OpenUSD fork: `/usr/lib/usd/libusd_ms.dylib` (arm64e, DSC-only on shipping macOS; extract a standalone copy to RE). It backs QuickLook/Spotlight USD thumbnails, ModelIO, and any `SdfLayer::Open` on `.usdc`/`.usdz`. The vuln class is the desync between three attacker arrays in a mesh prim — `faceVertexCounts`, `faceVertexIndices`, `points` — plus the crate section-count fields.

## WHERE it recurs — derive the sibling routines, do NOT hardcode a list

The seed bug is `HdMeshUtil::ComputeTriangleIndices` (real symbol verified in 26.5 binary). Do not memorize an address; re-derive the live candidate set each session, because addresses slide and Apple patches one chokepoint at a time.

Step 1 — enumerate the family by symbol, current binary:
```
nm libusd_ms.dylib | c++filt | grep -E 'HdMeshUtil::(Compute|Enumerate)|Hd_VertexAdjacency::BuildAdjacencyTable'
```
This surfaces the real sibling set (all confirmed present in 26.5): `ComputeTriangleIndices`, `ComputeQuadIndices`, `ComputeTriQuadIndices`, `_ComputeQuadIndices`, `ComputeQuadInfo`, `_ComputeNumQuads`, `EnumerateEdges`, `ComputeQuadrangulatedPrimvar`, `ComputeTriangulatedFaceVaryingPrimvar`, `ComputeQuadrangulatedFaceVaryingPrimvar`, `Hd_VertexAdjacency::BuildAdjacencyTable`. Each takes a `VtArray<T>*`/`vector<T>*` output sized by the caller and an index computation influenced by attacker topology — same shape, must be re-checked individually.

Step 2 — find every routine that mixes a 32-bit accumulator over `faceVertexCounts` with a buffer sized from a separate count. Pattern-match the disasm for a sum-accumulator inside a backward loop that truncates to 32 bits:
```
add x?, x?, w?, sxtw      # 32-bit signed accumulator: discards high bits, sxtw back
... subs/cmp ... b.ne <loop top>
```
A census of `libusd_ms.dylib` for `add x?, x?, w?, sxtw` inside a `b.ne` backward loop yields the wrap candidates. Real hits from prior census (verify offsets live): `UsdGeomMesh::ValidateTopology`, `PxOsdMeshTopologyValidation::_ValidateFaceVertexIndices`, `PxOsdMeshTopologyValidation::_ValidateCreasesAndCorners`, `HdMeshUtil::EnumerateEdges`, `adobe::usd::joinObjIntermediates`, `OpenSubdiv::Sdc::Crease::SubdivideEdgeSharpnessesAroundVertex`. CULL the false positives: a routine where `sxtw` computes a *base address* outside the inner write loop is not an accumulator (this is exactly how `SubdivideEdgeSharpnessesAroundVertex` failed the test). CULL the validators: `UsdGeomMesh::ValidateTopology` / `_Validate*` wrap and false-pass invalid topology, but they are *informational*, not hard gates — a wrap there is only useful if a downstream *consumer* uses the same data without re-checking.

Step 3 — for each surviving candidate, the only thing that matters is reach (see TRIGGER SURFACE). A real OOB write primitive that is only reachable from a non-default render mode is not a 0-click bug.

Crate side: the parser is `Sdf_CrateFile::CrateFile::_Read*`. The relevant leaf is `Usd_CrateFile::CrateFile::_ReadTokens<Reader>`, calling `TfFastCompression::DecompressFromBuffer(src, dst, srcSz, dstSz)` (real symbol). Audit each `_Read*` section reader for the same "declared size vs actual decompressed size" discard. Prior audit found `_ReadTokens` is the only one that discards the return value; `_BuildDecompressedPathsImpl`, `_DecodeIntegers`, `_ReadFields/_ReadSpecs/_ReadFieldSets` all bound against the real size — re-confirm on the current binary before trusting that.

## Controlling fields (what the attacker authors in the file)

Mesh prim, written into the USDC/USDZ:
- `faceVertexCounts` — array of per-face vertex counts. Their **32-bit sum drives the write cursor** in the tessellation loop. Wrap/desync this against the other two arrays. Precise seed trigger: `faceVertexCounts = [0x55555559, 0x55555559, 0x55555559]` — the true sum is huge but truncates to `11` in u32, so the caller sizes a tiny buffer while the loop intends 11 entries.
- `faceVertexIndices` — array of vertex indices. These bytes are the **attacker-chosen `int32` values written OOB** (proven byte-perfect: distinct crash values 0xDEADBEEF / 0x11223344 / 0x12345678 / 0xCAFE0000 each appeared in the faulting store register). Make this array *small* (16-32 entries of sentinel int32) so the per-iter bounds check is satisfied for several iterations, entering the non-degenerate write path before falling back to the zero-write degenerate path.
- `points` — vertex positions; `points.size` is one of the counts the caller may size against. Keep it small (e.g. 3) to maximize the desync.
- `subdivisionScheme = "catmullClark"` — this is the USD default and the one that routes through the triangulation path on the thumbnail renderer. Set it explicitly.

Tune K (the truncated sum) to control how many bytes you write per call. `K=2` (resize(2)=24B → 32B chunk) yields ~8 OOB bytes inside chunk slack on MTE; `K=11` (NV=0x5555555B, 3*(NV-2) mod 2^32 = 11, resize(11)=132B → 144B chunk) yields ~12 OOB bytes. On pre-MTE hardware the loop runs unbounded (~4 GB of attacker bytes).

Crate prim (TOKENS section header in the `.usdc`):
- `uncompressedSize` (u64) — declared decompressed length; **set larger than what your LZ4 payload actually decompresses to**. The walker `strlen()`s the tail `[actual_decompressed_end, declared_end)`.
- `numTokens` (u64) — token count the walker tries to fill.
- `compressedSize` (u64) — bytes the LZ4 reader consumes; supply a payload that decompresses *short*.

## DIFFERENTIAL — 26.5 (bounded) vs 26.4.1 (unbounded)

This is variant-hunt gold: Apple patched the seed in 26.5 by adding a per-write bound, and you find live siblings by checking which ones *don't* route through the patched chokepoint.

`ComputeTriangleIndices`: 26.4.1 unbounded; 26.5 added a count-loop face-iteration desync fix. 26.4.1 forward-scans the cursor across multiple sub-3 faces (`cmp w15,#2 / b.gt`); 26.5 single-face-advances (`cmp w12,#3 / b.ge`) and adds explicit per-write bound checks `ldrsw x8,[x23]; cmp x25,x8; b.ge err`. Fingerprint the fix by its new error strings, xref'd ONLY from this function in 26.5:
- `"Triangle index out of bounds [%s]"`
- `"EdgeIndices index out of bounds [%s]"`
- `"PrimitiveParams index out of bounds [%s]"`

To diff: extract both versions' `libusd_ms.dylib` from the two DSCs (they ARE in the cache at `/usr/lib/usd/libusd_ms.dylib`; use `ipsw dsc macho` / `ipsw dsc disass` with the FULL path, not a bare image name). Per-function-family size-delta diff; the function that GAINED a guard (`umulh+cmp` overflow check, `cmp+b.hs` bound, or an exact-size check) in NEW is the patched chokepoint. Then ask: do its data-shape SIBLINGS share that chokepoint? If yes, no unfixed sibling (the patch closed them all at once). If a sibling bypasses the patched chokepoint, it is a LIVE candidate.

Known result of that diff (2026-05-31, treat as a prior, re-verify before relying): on 26.5 the EXR interleave class and the HdMeshUtil class are each fixed at a *single shared chokepoint*, and the structural siblings were already correct — so the easy unfixed-sibling hunt in *this* binary is tapped out. `_ComputeNumQuads` already single-face-advances (never had the desync). `ComputeQuadIndices/TriQuadIndices/EnumerateEdges/...FaceVaryingPrimvar` are byte-identical-size 26.4.1↔26.5. To find a LIVE-on-26.5 bug you must (a) target a *different* 26.5-patched framework and find a sibling that doesn't route through the patched chokepoint, or (b) find a 0-click *consumer* reach for one of the unpatched-but-currently-unreachable wrap routines (EnumerateEdges, the validators).

## TRIGGER SURFACE — reach the leaf without wedging the host

This is the most important operational rule and the one most likely to burn a session.

USE the ModelIO CPU tessellation path. It runs the mesh math in-process on the CPU and reaches the vulnerable leaf:
```objc
MDLAsset *a = [[MDLAsset alloc] initWithURL:url];          // parses USD via libusd_ms
for (MDLObject *o in a) { /* force resolution */ }
MDLMesh *m = ...;                                          // submeshes, vertexCount
[m addNormalsWithAttributeNamed:MDLVertexAttributeNormal creaseThreshold:0.0]; // drives CPU tessellation
```
`MDLAsset initWithURL` + iterating objects + `addNormalsWithAttributeNamed:` / `vertexCount` / `submeshes` forces the CPU tessellation that calls into `HdMeshUtil`. A baseline-vs-malicious differential is observable even short of a crash (e.g. benign asset yields `MDLMesh`, malformed yields a bare `MDLObject`).

Do NOT use SceneKit / `SCNView` / `SCNScene` / any GPU renderer to trigger this on a headless target. GPU rendering of a malformed USD wedges WindowServer on a headless box and you lose the host. The CPU ModelIO path is the safe leaf-reach.

Real-world reach (for the impact framing, once you have the leaf firing via ModelIO):
- QuickLook / Spotlight `mdworker` on a `.usdz` / `.usdc` / `.usda` = 0-click (file lands in a browsed folder, gets thumbnailed/indexed) to 1-click (AirDrop /Ask preview, Mail attachment preview).
- `.usdc`/`.usda` route to `HydraQLThumbnailExtension → HydraRenderingService.xpc` (uid=501, unsandboxed, holds `kTCCServiceSystemPolicyAllFiles` = full disk access). `.usdz` routes through `RAQLThumbnailExtension` via AssetViewer.framework (sandboxed, hardened-process) — a *different*, harder reach. So `.usdc`/`.usda` is the stronger reach for THIS bug class.
- IMPORTANT reach caveat verified at runtime: the QuickLook/HRS thumbnail path triangulates *every* mesh through `HdSt_TriangleIndexBuilderComputation::Resolve` regardless of declared topology. So `ComputeTriangleIndices` is reachable 0-click, but the QUAD/EDGE siblings (`ComputeQuadIndices`, `EnumerateEdges`, ...) are NOT reachable from the default thumbnail path — they need interactive render modes (wireframe, selection, Reality Composer Pro). `EnumerateEdges`' only caller chain is `HdMeshEdgeIndexTable → HdxSelectionTracker::_GetSelectionOffsets`, which requires host-driven selection state, not authorable in the file. Don't waste cycles building quad/edge crafts for the 0-click vector.

## VERIFY — GATE-0 runtime artifact (mandatory) + FAR sanity

Static disasm of the missing bound is the ARGUMENT, never the proof. Ship a runtime artifact:
- A crash/panic IPS with the vulnerable function on the faulting thread, OR a dtrace/log line showing the leaf ran on attacker bytes, OR captured side-effect output (leaked bytes the attacker could not supply, or a readback of changed state).

For the write primitive, the crash IPS must survive §9d (NULL-deref vs controlled write):
1. Read FAR and the faulting store in the IPS. The seed crashes hit a `str w9, [x8, #imm]` style store with `x9` = the attacker's `faceVertexIndices[i]` value.
2. FAR must be NON-ZERO and point into a mapped heap chunk (an MTE-tagged neighbor on M-series, or a genuine OOB slot on pre-MTE hardware). Crash signature should be `EXC_ARM_MTE_TAGCHECK_FAIL` / a tag-check fault on an adjacent slot, not a NULL-deref SIGSEGV.
3. The "what" register must hold an attacker-derived value — cross-reference it to the exact int32 you authored in `faceVertexIndices`. Run the PoC 3+ times with *different* authored values (e.g. 0xDEADBEEF, then 0x12345678, then 0xCAFE0000) and confirm each appears in the faulting register. Identical-across-runs distinct values kills the "coincidence/constant" rejection.
4. `malloc_size()` check: confirm the OOB is real, not chunk slack. `resize(K)` of a `VtArray<int>` requests `K*4 + header` bytes; verify the requested size rounds up to a class strictly smaller than `K*4 + your_overflow`.

For the crate read primitive: the artifact is the walker entering uninit memory. On Pixar usd-core (same source) the bloated `uncompressedSize` makes the identical code emit `"Tokens section not null-terminated in crate file"` + `"Crate file claims N tokens, found M"` — that proves `strlen` walked past the real data. On Apple's binary, capture the equivalent (os_log may be silent; a class/pixel differential through ModelIO or QuickLook is the fallback observable).

## Impact / tier

- Write primitive (`ComputeTriangleIndices`), attacker-controlled int32 OOB write, 0-click via QuickLook/Spotlight into HydraRenderingService (FDA TCC, uid=501): the WRITE half of an RCE chain. Demonstrated as byte-perfect write-what-where = Tier-B to Tier-A. Tier-S needs an info-leak partner for ASLR defeat + heap groom + PAC bypass (not yet built; the EXR pairing was proven INFEASIBLE — different processes, EXR is write-not-read, EXR-in-USDZ goes through nanoexr not libAppleEXR).
- On MTE/MIE hardware (M5+) the per-call OOB is bounded to chunk slack (~8-12 bytes) and the chain crashes at the boundary; on pre-MIE hardware (M1-M4, Intel, MTE-off iOS) it is an unbounded multi-GB adjacent-heap corruption. State this stratification honestly in any submission.
- Crate `_ReadTokens` uninit read: currently Tier-D / NEG-risk. The leak channel is closed at the allocator layer — Apple's `_ReadTokens` uses `malloc_type_malloc(..., Tf_TokenBuf_tag)` (typed zone) which scrubs allocations to zero on return, independent of Hardened Runtime. The bug is structurally real and would be patched, but the observable is a 1-bit oracle ("was slot N non-null"), not heap exfil. Do NOT submit standalone without a heap-grooming or pixel-content leak demonstration.

## KNOWN WALLS (do not re-hunt these blind)

- **happly inline binary PLY is DEAD.** The hypothesis "truncated binary PLY leaves `emplace_back`'d slots with heap residue → leaks into vertex color → pixels" is DISPROVEN. `std::vector<T>::emplace_back()` for fundamental `T` (float/uchar/int) does *value-initialization* = zero (C++ §23.3.6.5; libc++ implements it correctly), even over reserve()'d backing storage. A failed `stream.read` leaves the slot at 0, not residue. Apple ships happly inlined with zero EOF checks but the leaf primitive is defeated by libc++ semantics. The `property list int int` count=0xFFFFFFFF → `resize(4294967295)` → ~16 GB alloc → `bad_alloc` is pure memory-exhaustion DoS = NEG. When auditing any C++ container path, distinguish: `emplace_back`/`resize` = value-init (zero) vs `unique_ptr<T[]>(new T[N])` (no parens) / raw `malloc + reinterpret_cast` = default-init (uninit). Read the C++ source, not a C mental model.
- **`Hd_VertexAdjacency::BuildAdjacencyTable+452` is NULL-deref DoS, not a controlled write.** It was overclaimed once as a "second write primitive". The crash IPS showed FAR=0: attacker set `numPoints=0x53000001` (1.4B), `resize(numPoints)` tried ~11 GB, failed, left `this->m_data` NULL; the first loop write at `[NULL+0]` faulted. This is the §9d trap exactly — attacker controls the WHAT (`numPoints*2`), not the WHERE (forced NULL by the failed resize). NEG. Also byte-identical 26.4.1↔26.5 (unpatched) but the 26.5 ComputeTriangleIndices early-return short-circuits before the allocation, so even the DoS doesn't fire on 26.5 with the seed PoC. Re-confirm FAR before ever re-evaluating.
- **The mesh validators are not gates.** `UsdGeomMesh::ValidateTopology` / `PxOsd...::_Validate*` wrap their 32-bit accumulators and false-pass bad topology, but they are informational, not hard security checks in the Hydra render pipeline. A wrap there is only exploitable via a downstream consumer that re-uses the data unchecked — and the only known same-wrap consumer (`EnumerateEdges`) is selection-mode-only, not 0-click.
- **Quad/edge siblings are unreachable 0-click.** See TRIGGER SURFACE — the thumbnail path triangulates everything; quad/edge code needs interactive modes. Do not build quad/edge USDZ crafts for the QL/AirDrop vector.

## appleworm-mem loop

Each finding lands a memory entry as it lands, not at session end. After any concrete result on this class:
1. Append/update the relevant `project_*usd*` / `project_*modelio*` topic file in the memory dir with: the live symbol + current offset (re-derived, not copied), the exact controlling-field craft, the runtime artifact path (crash IPS / log), and the FAR/`malloc_size` verdict.
2. If it's a DEAD wall, write the disproof crisply (what was assumed, what the binary/libc++/IPS actually showed) so it is not re-hunted.
3. Keep the `MEMORY.md` index line to one sentence under ~200 chars; put detail in the topic file.
4. Cross-link related entries (`[[project_usdz_hdmeshutil_oob]]`, `[[project_usdc_readtokens_oob]]`, `[[project_usdz_buildadjacency_neg]]`, `[[project_binary_ply_audit]]`, `[[project_modelio_variant_hunt_2026-05-19]]`, `[[project_appleworm_exr_usd_diff_2026-05-31]]`).
