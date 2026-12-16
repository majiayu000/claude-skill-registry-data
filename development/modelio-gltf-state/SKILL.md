---
name: modelio-gltf-state
description: Use when auditing Model I/O/libusd_ms glTF import/export paths for accessor-index OOB reads and poisoned animation state that downstream code trusts.
---

# Model I/O glTF accessor / animation-state hunting

## Invariant

A glTF importer must validate every attacker-controlled index against the actual array it indexes, and an error sentinel must not create a partially-valid cache object that downstream serialization/rendering later trusts. If `times.size() > 0` is used as the only guard for rotation/scale/translation serialization while the paired values vector is empty or null, the importer has converted a validation failure into poisoned state.

## Derive-don't-hardcode

Do not hunt a fixed CVE trigger. Re-derive the live glTF importer path in the current `/usr/lib/usd/libusd_ms.dylib` and Model I/O stack.

1. Enumerate glTF-specific symbols and strings from the current binary:

```sh
nm /path/to/libusd_ms.dylib 2>/dev/null | c++filt | rg -i 'gltf|accessor|animation|sampler|rotation|translation|scale|usdcat'
strings -a /path/to/libusd_ms.dylib | rg -i 'accessors|bufferViews|animations|samplers|channels|input|output|rotation|translation|scale|AnimationCache|getAccessorElementCount'
```

2. Build a SINK/BOUND/GATE/REACH table for every decoded glTF index:

```text
field=<animations[i].samplers[j].input|output|channels[k].sampler|accessor.bufferView|mesh.primitive.indices|...>
sink=<array/vector deref or cache fill>
bound=<actual array length checked?>
gate=<error propagated or sentinel returned?>
reach=<usdcat|MDLAsset|QuickLook|Spotlight victim>
```

3. Treat any function that returns `0`, nil, or an empty vector on an out-of-bounds accessor as suspicious until the caller proves it treats that value as an error. A silent `0` can be valid data (`count == 0`) or an error sentinel; if downstream code cannot distinguish those cases, it is a state-poisoning candidate.

4. After one bad index is understood, sweep siblings in the same importer: input accessor, output accessor, bufferView index, sparse accessor fields, animation channel target path, skin inverse-bind matrices, morph target arrays, material texture indices, mesh primitive indices, and node/scene references. The bug class is the index/state invariant, not one field name.

## Gated-vs-ungated differential

The strongest proof is a side-by-side branch comparison:

- **Gated path:** the importer checks `index < array.size()` and returns a hard parse error that prevents cache creation, serialization, or rendering.
- **Ungated path:** the importer notices the invalid index but returns a benign-looking sentinel (`0`, nil, empty vector), then still creates an object whose related fields are inconsistent.
- **Downstream trust:** a later serializer/renderer checks only one member of the pair, such as `times.size()`, and assumes `values.data()` is non-null or equally sized.

For each candidate, write the exact paired invariant:

```text
animation sampler: input accessor valid -> times populated; output accessor invalid -> values empty; serializer checks only times -> null/OOB read
```

If the invalid index is rejected before any downstream consumer sees state, record a bounded `parsed`/`rejected` result. If the downstream consumer receives inconsistent state, keep the lead alive until Gate-0 proof or a real wall.

## Controlling Fields

The attacker controls these bytes in `.gltf` JSON or `.glb` chunks:

- `animations[*].samplers[*].input` and `.output`
- `animations[*].channels[*].sampler` and `.target.path`
- `accessors[*].bufferView`, `byteOffset`, `count`, `componentType`, `type`, and sparse accessor members
- `bufferViews[*].buffer`, `byteOffset`, and `byteLength`
- `meshes[*].primitives[*].indices`, `attributes`, `targets`, and material index
- `skins[*].inverseBindMatrices`, `joints`
- `nodes[*].mesh`, `skin`, `children`, and scene membership

Keep the container structurally valid. Mutate one index/count relationship at a time so the sample still parses far enough to reach the Model I/O/libusd_ms importer and any downstream serializer.

## Trigger Surface / Reach

Use two stages:

1. **Root-cause lab:** drive the file through Apple code, not a hand-written fake object. Good lab entrypoints are `usdcat <trigger.gltf>`, `MDLAsset initWithURL:` on the `.gltf`/`.glb`, and any Apple command-line tool or framework consumer that loads libusd_ms on the current build. This stage proves the leaf and minimizes the field.
2. **Boundary proof:** deliver the minimized file to a distinct Apple victim/consumer that ingests attacker bytes across a real boundary: QuickLook thumbnail/preview, Spotlight `mdworker`, Finder/Files preview, Mail/Messages/AirDrop preview, or another Apple app/service that opens the file. A custom harness that constructs a fake animation object and calls the vulnerable leaf is HOLD/root-cause only.

Before a headless run, confirm the chosen boundary is safe on that host. Prefer CPU Model I/O paths for root-cause; bound QuickLook/Spotlight invocations with a timeout and cleanup.

## Gate-0 Verify

Static index reasoning is not a finding. The runtime artifact must prove the bug fired in shipping Apple code:

- **OOB read / memory corruption:** crash IPS from an Apple victim with the vulnerable glTF/libusd_ms function on the faulting thread, non-zero FAR when applicable, and the faulting load tied to an attacker-controlled index.
- **Poisoned state:** log/readback/crash showing a downstream Apple serializer/renderer consumed an inconsistent cache (`times` populated, paired values empty/null) created from attacker input.
- **Baseline:** a valid glTF with the same surrounding structure succeeds, and a denied/public-capability baseline proves the attacker did not already have the observed effect.

For null dereferences and clean process restarts, record the result as DoS-only unless the crash bypasses a security boundary, causes persistent data loss/state corruption, or is converted into a stronger primitive. Do not package a recoverable Model I/O null deref as a standalone bounty finding.

## Known Walls

- **CVE-2025-43377 is patched and not an open lead.** Apple lists it under Model I/O as an out-of-bounds read addressed with improved bounds checking; use it as an evidence anchor for the bug class, not as a target to re-submit.
- **Bynario glTF null derefs are methodology anchors, not automatically bounty-ready.** A poisoned `AnimationCache` crash demonstrates missed error propagation, but APPLEWORM still requires distinct-victim Gate-0 proof and impact beyond recoverable DoS before packaging.
- **Same-process fake-object repros do not count.** If the harness constructs the inconsistent animation/cache object itself and calls a downstream serializer directly, the result is self-boundary HOLD until a real Apple importer creates that state from attacker input.
- **`usdcat` alone is root-cause unless the claim is explicitly a user-opened Apple parser crash.** Prefer QuickLook/Spotlight/Apple app consumers for submission proof.

## appleworm-mem Loop

Record the anchored action before mutating:

```sh
./bin/appleworm-mem feedback action \
  -lead modelio-gltf-accessor-state-<build> \
  -action-type mutation \
  -boundary "glTF file -> ModelIO/libusd_ms -> Apple consumer" \
  -target "libusd_ms:gltf-accessor-state" \
  -input "mutate one accessor/output/sampler index in valid glTF seed" \
  -cheap-filter "seed parses; only one index/count invariant changed" \
  -oracle "usdcat/MDLAsset root-cause, then QuickLook/Spotlight victim artifact" \
  -expected-artifact "IPS/log/readback proving Apple consumer used poisoned state" \
  -provenance "source_rev=<sha>;target_build=<build>;input_sha256=<sha256>" \
  -stop-rule "distinct-victim artifact or hard wall with exact rejected field"
```

Record a bounded sibling:

```sh
./bin/appleworm-mem observe -lead modelio-gltf-accessor-state-<build> \
  -surface ModelIO-gltf \
  -strategy accessor-state-differential \
  -outcome parsed \
  -class memory-safety \
  -method disasm-diff \
  -location "libusd_ms:<function>" \
  -note "field=<field> rejected before cache creation by <gate>"
```

Record a real artifact:

```sh
./bin/appleworm-mem observe -lead modelio-gltf-accessor-state-<build> \
  -surface ModelIO-gltf \
  -strategy accessor-state-differential \
  -outcome crashed \
  -class memory-safety \
  -method runtime-trace \
  -location "libusd_ms:<function>" \
  -evidence <victim.ips> \
  -note "glTF <field> poisoned <cache>; distinct Apple victim consumed it"
```

## Evidence Anchor

- Bynario, "The idea behind Bynario" (2025-11-04): reports CVE-2025-43377 in Apple Model I/O/libusd_ms as a glTF accessor-index OOB read, plus related glTF animation null dereferences caused by invalid accessor indices returning `0` and downstream serialization trusting inconsistent animation state.
- Apple security content for macOS Tahoe lists CVE-2025-43377 under Model I/O as an out-of-bounds read addressed with improved bounds checking.
