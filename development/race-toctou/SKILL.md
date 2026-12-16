---
name: race-toctou
description: >
  Hunt time-of-check/time-of-use and concurrency races at privilege transitions: a privileged
  component validates a resource (path, fd, signature, size, ownership) then re-resolves/uses it,
  letting an attacker swap the resource in the window — symlink flips at installers/updaters/backup,
  fd reuse, double-fetch of a shared/mapped buffer the attacker mutates between fetches, and
  setuid/launchd staging races. The observed mutation of state the attacker cannot otherwise change
  (or a controlled OOB from a double-fetched size) IS the artifact.
---

# race-toctou

## 1. Invariant

**A privileged op checks property P of a resource, then acts on the resource a second time; the attacker changes the resource between the check and the use, so the action runs on an object that never passed the check.** Classic forms: check path → open path (swap to symlink); validate size from a shared buffer → re-read size (double-fetch); verify signature of file → load file (swap after verify).

## 2. WHERE it recurs — deriving candidates

- **Privileged path ops** (installd, SoftwareUpdate, backupd, MobileInstallation, storagekitd, diskarbitration): `stat`/`access`/`codesign-verify` a path, then `open`/`rename`/`chown`/`copy` it without holding the vnode or using `O_NOFOLLOW`/`*at` + a stable fd. Attacker pre-creates or swaps a symlink in a writable staging dir.
- **Double-fetch of attacker memory**: a kernel/daemon reads a length/count from a user/shared/mmap'd buffer to size an alloc, then reads it AGAIN to drive the copy; the attacker mutates it in between (a second thread). IOKit `structureInput`/mapped descriptors, XPC shared memory, `IOMemoryDescriptor` re-reads. (Distinct from int-overflow: here the value is STABLE in the binary but the MEMORY changes between two loads.)
- **fd / object reuse**: a handle validated then used after the attacker closes+reopens to a different object.
- **TOCTOU on ownership/quarantine/qtn xattr**: validate an attribute, then act after the attacker clears/sets it.
- **IOKit pool/cache/descriptor lifecycle and ownership transitions**: a manager validates a client-owned surface, memory pool, mapping, or descriptor, then later reuses cached ownership/state after a flush, destroy, client-close, or cross-client handoff. Enumerate selector pairs as create/use/flush/destroy/client-close schedules, not single-call parser inputs. A newly added lock, retain, owner-client comparison, generation counter, or lifecycle-state check in a build diff is a confession that the old schedule needed runtime coverage.

Derive by: find check→use pairs on the SAME attacker-influenced resource with a yielding point (syscall, lock release, IPC) between; for double-fetch, find two loads of the same user/shared address feeding size-then-copy. Diff N↔N+1 for a newly-added `*at`/fd-stable/single-fetch-into-local as the confession.

## 3. VERIFY (Gate-0)

Build the racer (a tight swap loop / second mutator thread) and win the window enough times to show the OBSERVED effect: the privileged op acted on the swapped resource (file you control got the privileged write/read; a double-fetched size drove an OOB with non-zero FAR in mapped memory). A return code is not proof — show the mutated target (readback) or the crash IPS. Races are probabilistic: demonstrate repeatably (N/M hits) in the target's DEFAULT environment (no artificial scheduling, no contrived single-core pinning that the victim never runs under — §3b). Record `observe -outcome crashed|leaked` with the artifact.

## 4. Impact / walls

- Symlink-swap at a root file op → arbitrary write/read as root = **privesc, Tier-A/B**. Double-fetch → kernel controlled OOB = **Tier-A/S**.
- WALL: op uses `*at`/stable fd/`O_NOFOLLOW` or copies the value into a local before use (single-fetch) = no race. WALL: staging dir is root-only so the attacker cannot place the symlink (reach-blocked — the install-TOCTOU dead ends). WALL: the window is real but the post-swap path hits a second validation. WALL: not reproducible outside a contrived scheduler = §3b contrivance, NEG.

## 5. OSSerializeBinary double-fetch bridge

When a live IOKit call accepts an OOL `structureInput` but rejects `IOCFSerialize` XML, do not mutate XML further and do not hand-invent object tags from memory. Capture one known-good request from the public framework/API, decode its `0x000000d3` OSSerializeBinary graph, and make byte-identical re-encoding the cheap filter before any race attempt.

1. Preserve the graph shape first: collection/object headers, end-of-collection bits, object-reference indices, symbol/string lengths plus padding, and scalar widths. Treat references as graph edges, not copied values.
2. Oracle A: decoded graph re-encodes byte-for-byte to the captured request. If it does not, the encoder is not ready.
3. Oracle B: replay the re-encoded baseline through the same public API/selector and require the same success/result as the original. A kernel `kIOReturnBadArgument` means format/setup failure, not a race result.
4. Only then vary one legitimate numeric/data field while preserving the graph, confirm the changed value reaches the kernel, and place the two loads identified by disassembly/dtrace on opposite sides of the mutator window.
5. Race a shared or re-readable backing only. If `IOConnectCallMethod` copies `structureInput` once before the first vulnerable load, mutating the caller's original buffer cannot create a double-fetch; find the mapped/shared descriptor or stop with that exact copy-boundary wall.

Concrete evidence anchor: `IOSurfaceRootUserClient::create_surface` on 25F80 accepts a real `IOSurfaceCreate()` request with `structureInput` length 27796 (>4096 OOL), while every IOCFSerialize XML shape returns `0xe00002c2`. The captured wire begins with OSSerializeBinary magic `d3` and has public XNU libkern dictionary/symbol headers. This proves reach and format, not the race or a vulnerability.

Record the attempt with `./bin/appleworm-mem feedback action` before encoder/replay work and the paired observation afterward. Classify encoder mismatch or baseline replay rejection as `format-gate`; classify a copied-once input boundary as `reachability-wall`; record `crashed` only for a distinct-victim kernel panic/IPS whose faulting path and non-zero FAR prove the double-fetch consequence.

## 6. Lifecycle/ownership race coverage

For kernel managers with pool/cache/descriptor lifetimes, add a separate ledger row before declaring a race family covered:

`class=lifecycle-race+ownership-transition method=runtime-trace location=iokit:<manager>`

That row must list the concrete selector schedule, the object whose ownership/lifetime changes, the lock or reference boundary, and the external checker. Valid schedules include client A creates or maps, client B uses, A flushes/destroys/closes, then B reuses a stale descriptor or pool entry. Keep the calls ABI-correct and derive the schedule from disassembly or a build diff; do not blind-fuzz selector order.

Evidence anchor: CVE-2026-43805 / `IOSurfaceMemoryPool` (`IOSurfaceMemoryPoolBunch::newWiredMemoryDescriptorWithLength`, 25F84 to 25G72) patched an ownership/lifecycle window rather than a scalar parser. When a diff adds owner checks or lifecycle locking around an IOKit memory-pool path, requeue sibling managers for this class even if their single-call parser audit is clean.
