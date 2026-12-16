---
name: signature-scan
description: Use to hunt a bug SHAPE across a whole image (kernelcache / dyld-cache dylib / kext) when you have a pattern but no single target — encode the shape as a masked instruction signature (value+mask over opcode bits, register fields zeroed), anchor the scan on the SINK not the operation, then cheap-triage each hit by SINK/BOUND/GATE/REACH and read the verdict-COLUMN shape. Complements the N-1↔N diff and guided fuzzing; a scan hit earns a read, never proves a bug.
---

# Signature scan — turn a bug shape into a whole-image sweep

When you have a bug SHAPE (an unbounded counted copy, a mul-before-alloc, a signed index, a strip-without-floor) but not one target, scan the whole image for every instance instead of eyeballing. This is the THIRD finding method alongside the N-1↔N diff and structure-preserving guided fuzzing (`lead-brainstorm`), and it is how a single fix generalizes to its unfixed siblings across an image.

## Masked instruction signature (match the operation, not the registers)

A literal byte search for `mul w8,w1,w0` pins those registers and misses the same multiply in `w10,w2,w3`. Instead match `(W & mask) == (value & mask)` with ONES over the opcode bits and ZEROS over the register fields, so any register combination of the SAME operation hits.
- Parse the Mach-O load commands and scan ONLY `(__TEXT,__text)` — no string/data coincidences, and every hit gets a real vmaddr.
- Example — 32-bit `MUL`: value `0x1b007c00`, mask `0xffe0fc00`; the mask covers the `Ra==xzr` field so it correctly EXCLUDES `madd` (a different op with a live accumulator).
- Narrow toward the bug with COMPOSITE conditions (keep a `mul` hit only if a `bl` to an allocator follows within N instructions — the product feeds a size). Every narrowing condition can ALSO drop a real bug, so run broad to be safe and narrow only to prioritize.
- ARM64 constant caveat: a mask/immediate built with `movk` REPLACES a field, it does not OR — fold multi-chunk constants with a script, never by eye.

## Anchor the scan on the SINK, not the operation

One scan anchored on a length-driven copy sink (`bl _memcpy` / `_memmove` / `__memcpy_chk`) enumerates the ENTIRE copy attack surface of an image in one pass. Then triage each hit with four crude textual checks over the per-function disasm:
- **SINK?** reaches the copy call.
- **BOUND?** a `cmp`+`csel` producing the length register — OR a byte-width load (`ldrb w2`) that PHYSICALLY caps it at 255 (the width IS the bound; a cmp-only eye misses this).
- **GATE?** a `bl` to an entitlement / privilege helper before the copy.
- **REACH?** present in the dispatch-table reachable set (for user-client reach see `iokit-userclient-reach`).

Only **unbounded + ungated + reachable** survives. Bias deliberately toward over-producing candidates: a false candidate costs one read; a dropped bug costs the finding.

## Read the VERDICT-COLUMN shape (the pattern is itself data)

Don't just filter hits — read the shape of the whole verdict column:
- uniformly **BOUNDED** → the devs were careful about lengths here; look elsewhere.
- uniformly **GATED** → the whole surface hangs off ONE shared gate helper; **attack the gate** — the logic bug lives in the shared check, not in any individual copy.
- two lonely candidates among otherwise-safe code → those two were FORGOTTEN; read them first.

## Calibration (a hit is a lead, never a bug)

A scan hit earns a ten-minute human read, nothing more — it never proves a bug. Expect noise: the "36 hits, 0 bugs" calibration is normal. The scan's job is to make the surface finite and ranked, not to find the bug for you; the read + caller-trace (`apple-verify-memsafety` §9) does that.

## Evidence anchors

Methodology from the apple-kernel-vulnerability-research corpus (ch. 14). Real APPLEWORM shapes this generalizes: the EXR `CompressedInterleave4` dimprod (mul → undersized alloc), the AppleH264SW unbounded counted store (`str w9,[x12],#4` driven by an attacker count), the AppleUSBFTDI `subs w9,w9,#0x2` strip-without-floor. Each is a signature you can sweep an image for.

## Known walls

- A hit is NOT a bug — every survivor still needs the caller trace (a floor two frames up kills it, `apple-verify-memsafety` §9) and a runtime artifact (Gate 0). Scanning is FINDING, never proof.
- Over-narrowing the signature drops real bugs; keep the register fields masked out and the composite conditions loose.
- A signature over a whole `dyld_shared_cache` is slow — extract the single dylib/kext first (`macos-re-proof-workflow` throughput rule) and scan the extracted Mach-O.

## The loop

`appleworm-mem recall` for the surface; encode the shape; scan the extracted image; rank survivors by the four-column triage; hand the top survivor to the matching class skill + `verify-on-target`. Record: `appleworm-mem learn -surface <image> -claim "<shape signature + the verdict-column read: bounded/gated/lonely>"` so the next sweep resumes instead of re-scanning cold.
