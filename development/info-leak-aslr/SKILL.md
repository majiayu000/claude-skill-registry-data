---
name: info-leak-aslr
description: >
  Hunt information disclosure that defeats ASLR/kASLR or leaks heap/other-process/kernel bytes: an
  uninitialized buffer, an over-long read (length > populated), a struct with padding/handle/pointer
  fields copied out, or a size desync that returns slack memory to a less-privileged reader. The
  leaked bytes the attacker provably could NOT supply (a pointer, a slide, another process's or the
  kernel's data) ARE the artifact and a chain enabler. Grounded in the USDC _ReadTokens uninit-heap
  read and the device-served-data anti-pattern (attacker's own bytes are NOT a leak).
---

# info-leak-aslr

## 1. Invariant

**A reader receives more bytes than were legitimately initialized/owned: uninitialized heap (alloc without bzero, declared-size > decompressed/actual), a copy-out whose length exceeds the populated region, or a struct whose padding/pointer/handle fields are serialized out — disclosing a pointer (ASLR/kASLR defeat) or another principal's data.** The bug is the missing zero-fill / the length that outruns real data.

The decisive trap (device-served-data / loopback, § "Device-served data"): the leaked bytes must be ones the attacker CANNOT supply. If the PoC "recovers 0xCC" but the attacker sent 0xCC, it proves loopback, not disclosure. Real leak = kernel/heap POINTERS, ASLR slide, other-process/other-file content, true uninit residue.

## 2. WHERE it recurs — deriving candidates

- **Uninitialized buffer**: `malloc`/`IOMalloc`/`resize` without `bzero`/`memset`, then a partial fill, then the WHOLE buffer copied out. Tell: alloc(N) → fill(actual<N) → copyout(N). USDC `_ReadTokens` discards `DecompressFromBuffer`'s actual length and walks `[actual, declaredUncompressedSize)` of uninit heap. (Note libc++ `emplace_back` value-initializes fundamentals to 0 — the happly PLY "leak" was DEAD for this reason; verify the language semantics before claiming uninit.)
- **LZ77 distance beyond valid history**: a decoder that bounds a back-reference distance against window SIZE instead of bytes actually written (`whave` + output produced) copies stale window heap into the output. In-bounds and crash-free, so fuzzing without a guard-filled window cannot see it. Oracle: guard-fill the allocator hook (zlib `zalloc`) or caller scratch (libcompression `scratch_buffer`), send a stream whose first distance exceeds produced output, count guard bytes in the output, and pair with a valid-distance control. Reference: CVE-2026-28920 (Apple zlib fork `inflate_fast`).
- **Length > populated copy-out**: a reply/serialize that uses a DECLARED or wire length larger than what was decompressed/parsed, returning trailing heap. mDNS/codec/archive readers. (Watch the mDNS MINFO wall: the "leak" was a clean roundtrip of attacker rdata = loopback, NEG.) CORRECTION 2026-12-13: the same MINFO path was a real cache-size vs in-memory-layout OOB write (CVE-2026-43666, fixed mDNSResponder-2881.120.11 / macOS 14.8.7, 15.7.7, 26.5). A loopback verdict kills only the leak claim; before walling, diff the rrtype's allocation size against its in-memory struct across SetRData/GetRDLength/putRData/GetRDLengthMem.
- **Struct padding / pointer / handle disclosure**: a kernel/daemon copies a struct out to a less-privileged reader with pointer fields, mach port names, or compiler padding not cleared (`copyout` of a struct with a `void*`/`vm_address_t`/`OSObject*`). Even one pointer = kASLR defeat.
- **Size desync between two views**: a descriptor/buffer whose "size" the privileged side trusts to be larger than the data, returning slack.
- **Passive property / diagnostic publication (no call)**: a kernel/daemon writes a raw pointer into a *readable* registry/property surface — an IORegistry property, a `sysctl`, an NVRAM diag entry, a powerd/stats dictionary — and a sandboxed reader gets it with NO method call or copyout. The leak is publication, not a length bug. Derive by enumerating every IORegistry property (`IORegistryEntryCreateCFProperties` recursively, or walk `ioreg -l`) and scanning CFData/CFNumber/array leaf values for Apple-Silicon kernel-heap words (`0xfffffe…`/`0xffffff…`); cross-check against known fixed constants. Anchor: CVE-2026-20695 — `IODTNVRAMDiags` published its per-variable heap address in the `Stats`→`Init` field (44+ addresses via one property) and `IOPMrootDomain` leaked buffer addresses via `IOPreviewBuffer`; fixed 26.4. That exact CVE is patched, so the live play is VARIANT ANALYSIS: grep sibling property-publishing services on the current build for the same pattern.

Derive by: find copy-out/serialize/reply sinks and check whether the LENGTH is the actually-populated length or a declared/over-large one; check whether the source buffer is zero-initialized; check structs crossing a privilege drop for pointer/padding fields. Diff N↔N+1 for a newly-added `bzero`/length-clamp as the confession.

## 3. VERIFY (Gate-0)

Trigger the read and CAPTURE the leaked bytes. Prove they are non-attacker-supplyable: identify a kernel/dyld/heap POINTER (high canonical address, matches a known image slide), or content from another file/process. Show the bytes vary run-to-run (uninit) or encode a slide. A leak that only echoes input = loopback = NEG. For the passive-publication sub-class specifically, the KASLR oracle is a reboot-diff: a leaked pointer that is STABLE within a boot but CHANGES across reboots is a randomized slide (real); a value identical across reboots is a fixed diagnostic constant, not a slide. Record `observe -outcome leaked -novel -note "<pointer/slide/foreign bytes captured, not attacker-supplied>"` → routes to the central findings sink.

## 3a. Leak oracle — guard-fill differential

"Not equal to my fill byte" is not proof that bytes were not attacker-supplied. Before recording `-outcome leaked`, run this differential and record `LEAK_ORACLE_VALID=1` only when all four checks hold:

1. **Guard-fill.** Every byte the attacker controls (payload, header and metadata fields, padding) carries a known guard pattern. Use at least two different guard patterns across runs so a coincidental match shows up.
2. **Control run.** The same input with the triggering mutation disabled shows no extra bytes at the claimed offset.
3. **Disjoint.** The claimed bytes are nonzero and contain no run that matches the guard set.
4. **Independent channel.** A second observation channel agrees, for example receiver-side application receipt as well as the packet capture, or a readback through a different API as well as the first one.

Record a failed oracle as KILLED-FP: `-disproof-class loopback-attacker-supplied` when the bytes match the guard set, `environment-side-effect` when only one capture tool sees them. Bytes the kernel emits in its own outgoing packets (fragment options, an ICMP error quote) that a distinct host captures are recorded with `-exfil-sink network-egress`. Anchor: the 2026-10 public guest-to-host write-up (Linux fix `6785011f8b16`) used these four checks before calling 32 emitted bytes a host leak.

## 4. Impact / walls

- kASLR/ASLR slide or kernel-pointer disclosure to a sandboxed/low-priv reader: **Tier-C/D** standalone, but a high-value CHAIN enabler (pairs with a write primitive for code exec) — state the chain.
- **Device-served kernel OOB read with userspace exfil:** **Tier-B/C minimum**, not Tier-D. When the attacker supplies a malformed USB/Thunderbolt/802.11 descriptor and the kernel leaks adjacent heap bytes to unprivileged userspace (`IORegistry`, `scan_result`, etc.), the KASLR-defeat primitive crosses a real boundary. Do not require a companion write primitive to keep it alive; capture the leak artifact first.
- WALL: loopback (attacker's own bytes) — the single most common false positive here; rule it out FIRST. WALL: the buffer IS zero-initialized (bzero/calloc/value-init) so the "uninit" is zeros. WALL: deterministic constant (no ASLR/no real residue). WALL: leaked region is unreferenced downstream so it never reaches the output (USDC tokens never hit the PNG — incomplete weaponization, HOLD not submit). WALL: a published value that does NOT change across reboots is a fixed constant, not a slide (NEG). Note the D/NEG tension for a bare KASLR leak with no paired write — it can be argued "info-leak w/o chain" (NEG); the defense is that a KASLR bypass is the archetypal ENABLING primitive (Apple paid CVE-2026-20695), so state the enablement explicitly.
