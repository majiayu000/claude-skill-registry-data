---
name: apple-verify-memsafety
description: >
  Memory-safety verification procedures for an Apple finding — caller trace (2+ frames),
  malloc_size OOB check, ObjC msgSend caller trace, NULL-deref vs controlled write, the IOKit
  IOExternalMethodArguments descriptor ABI table, and decoding the faulting instruction (read
  vs write). Use BEFORE claiming any OOB / UAF / heap / stack / type-confusion primitive, and
  before titling anything "OOB write" / "controlled write" / "write-what-where".
---

# Verify a memory-safety primitive (Apple)

A leaf `memcpy`/`memmove`/`str*`/store is NOT a vulnerability in isolation. The caller may bzero, length-gate, or reject early; the crash may be a NULL deref, an OOB *read*, or malloc slack. Run every check below and quote the disassembly in the report. Skipping one = rejection.

## §9 Caller trace (every memory-safety claim)
1. Decompile the leaf (where the primitive is).
2. `otool -tV <bin> | grep 'bl.*<leaf>'` OR Ghidra refs — find every caller.
3. Decompile each caller, 2+ frames up. Check for: `bzero`/`memset`/`IOMallocZeroData` on src; length validation (`cmp`/`b.lo`/`b.ne` to an error path); compliance/sanity check (USB spec, protocol framing); attacker-reachable path vs error path.
4. ANY caller defense kills the primitive → abandon. Quote the caller disasm showing absence-of-defense in the report. No caller trace = incomplete submission.

## §9b malloc_size runtime check (OOB heap-write claims)
Before "X-byte OOB past malloc(N)": `void *p = malloc(N); printf("%zu\n", malloc_size(p));`. If `malloc_size(p) >= N + X`, the OOB is inside slack → invalid (macOS rounds to the size class, e.g. malloc(0xFFFF) → 65536 usable on arm64e). Tag-specific allocators (`malloc_type_malloc(sz, tag)`) may have per-tag guard pages — check at runtime.

## §9c ObjC msgSend caller trace
`bl`-grep misses ObjC dispatch. For `-[Class method:]` callers: Ghidra with selref/classref parsing, OR find the `objc_msgSend$method` stub + grep its callers, OR manual class-hierarchy traversal if Swift-stripped. Don't claim "zero callers" without the msgSend check.

## §9d Crash ≠ exploit primitive (NULL-deref vs controlled write)
Inspect the crash thread's FAR + target register + stored w-register in the IPS.
- FAR = 0x0 → destination was NULL → DoS via NULL deref, NEG.
- FAR small (< 0x1000) → NULL + struct-member offset → still DoS.
- FAR high/unmapped → attacker-influenced but lands in wilderness → almost always DoS unless a heap groom places a target there.
- Tier-A/B controlled write requires: FAR in a valid heap chunk (MTE-tagged neighbor, or genuine OOB on pre-MTE hardware), crash signature `EXC_ARM_MTE_TAGCHECK_FAIL`/PAC-fail on the adjacent slot (not NULL-deref SIGSEGV), and the "what" register holding an attacker-derived value (cross-reference input bytes), not a constant/zero.
- Classic trap: `resize(attacker_size)` fails because the size is impossibly large (11 GB) → data ptr left NULL → later write at `attacker_offset` crashes FAR=0. Attacker controlled the *what*, not the *where*. DoS, not write-what-where.

## §9e IOKit/MIG descriptor consumption proof
Proving an argument *exists* is not enough — prove the vulnerable selector *consumes* it as the sink. Per-selector `IOExternalMethodArguments` offsets: `structureInput` 0x30, `structureInputSize` 0x38, `structureInputDescriptor` 0x40, `structureOutput` 0x58, `structureOutputSize` 0x60, `structureOutputDescriptor` 0x68. For each selector mark which fields it loads and which reaches the copy/DMA sink. `IOConnectCallStructMethod` supplies inband `structureInput`; raw `io_connect_method` can supply OOL input XNU wraps into `structureInputDescriptor` — NOT interchangeable. The PoC must pass the target buffer through the exact ABI field the selector consumes; a guard buffer on a different field is irrelevant. Submission needs per-selector disasm of the loaded offsets + runtime tracing the buffer reaches the sink.

## §9f Read vs write: DECODE the faulting instruction (mandatory before any "write" title)
A non-zero FAR clears §9d's NULL test but does NOT make the primitive a write.
1. Disassemble the EXACT PC from the IPS (`lldb`/`otool`/Ghidra). Read the opcode — do not infer from a nearby line.
2. PC is a LOAD (`ldr`/`ldur`/`ldp`/`ldrb`/`ldrh`/`ldrsw`/`ldar`) → the primitive is a READ, regardless of any `str` later in the loop (if the load faults first, the store never runs). An OOB read that faults a guard/unmapped page and the process restarts clean = recoverable DoS (NEG).
3. Controlled-WRITE requires the faulting PC to be a STORE (`str`/`stur`/`stp`/`strb`) whose value register holds attacker-derived bytes AND whose destination is a valid heap chunk per §9d.
4. Quote the decoded faulting instruction in the report.

## §2a MTE-blocked primitive → reproduce on the non-MTE M2
If a userspace memory-safety primitive can't fire on the primary host because MTE tag-faults at the adjacent granule (`EXC_ARM_MTE_TAGCHECK_FAIL`), that's a property of the TEST HOST, not the bug. Verify: `sysctl -n hw.optional.arm.FEAT_MTE` (1 = present). The **M2 Max (`sshpass -e ssh -o PubkeyAuthentication=no m2`, 192.0.2.10) is FEAT_MTE=0 on the same 25F80 build** — port the PoC there so a small-zone heap OOB overwrites a groomed neighbor. Use a small destination alloc (small dims) so the OOB lands in the small/tiny malloc zone among live neighbors, not a MALLOC_LARGE chunk before a guard page (guard-fault is MTE-independent and still only DoS). scp/sftp disabled — move files with `ssh ... 'cat > remote' < local`. M2 is SIP-off, so a kernel/system-boundary submission still needs SIP-on verification; a userspace commpage-user capability does not.

## §9g RULE ZERO — closure table, verify BOTH sides of the sink (before any "bounded/hardened" verdict)

A bounds check on ONE operand is not proof. Before writing "bounded / hardened / defended / no-bug" on a leaf, emit a CLOSURE TABLE: one row per attacker-reachable path naming the EXACT serializer bound (instruction + vaddr) for EVERY operand feeding the sink — index, length, offset, pointer, count, stride, pad, tag — on BOTH sides of the op. The bug lives in the GAP. Six recurring gap classes (each a distinct entry for the known-walls wall-record (b) "classes-not-attempted" list):
- (a) one operand checked, a sibling operand feeding the same sink unchecked;
- (b) check uses a GLOBAL/max limit while the sink uses a PER-record/per-buffer span;
- (c) check present on N selectors/call-sites but MISSING on a sibling;
- (d) `A - B` underflow where B can exceed A (huge length);
- (e) width/sign change between check and use (u64->u32 trunc, sxtw vs uxtw);
- (f) aggregate guard sums N-1 of N contributors to one fixed buffer; the omitted contributor has only an independent per-contributor check, no joint `sum(all) <= capacity`.

UAF/race: name the lock (acquire+release vaddrs) or refcount (inc+dec vaddrs) serializing the free against EACH use; one unproven window => report it OPEN. Type-confusion: name the type/tag/OSDynamicCast/DTYPE check that runs on ALL paths. A "hardened" verdict with no closure table is a build-bounded HOLD (GATE 0c), never a wall.

Evidence anchor: dawgyg/AppleResearch CODEX_DEEP_RE_RULES.md — HFS+ `hfs_swap_BTNode` checks keyLength<=516 (global max) yet `GetRecordByIndex` per-record span stays unbounded (gap b); CVE-2026-84505 opendirectoryd AuthenticationAuthority DisabledTags OOB (sibling-parser missing check).

## Real rejections these prevent
- **OE900000000025** (closed not-actionable): titled "controlled OOB write" but the PC was a `ldr` = an OOB READ (§9f). Also a self-inflicted same-process crash (no boundary).
- **SceneKit CVE-2026-28846** simpleAnimation: a real OOB write AND a real controlled-address OOB read, but every reachable manifestation reduced to recoverable DoS (stack canary + `type<kC3DBaseTypeCount` assertion catch it before the corrupted state is used). Mechanism ≠ impact — verify the WIN as hard as the wall.

After verifying: if the primitive reaches register control / arbitrary R-W / code-exec, load **apple-target-flags**. Before calling it submittable, load **apple-red-team**.
