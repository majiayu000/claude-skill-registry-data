---
name: kernel-groom-matrix
description: Use for XNU/IOKit UAF/OOB/type-confusion primitives that are crash-only, zone/lifetime known, heap-layout controlled, MTE/MIE blocked, Target Flag-adjacent, or when an Apple Kernel/File System CVE variant-map row is still unmapped.
---

# Kernel Groom Matrix

Use after a real kernel primitive fires on the current target or isolated VM. One failed spray is not a hard wall.

Reach precondition: grooming assumes you have REACHED the vulnerable selector. If an IOKit user-client selector still returns a `kIOReturn` refusal, that is a REACH problem, not a groom problem — characterize the gate via `iokit-userclient-reach` first (a refusal is usually setup/state/single-opener, not a wall). Grooming a selector you cannot call is wasted effort.

## 0. Pre-Primitive Variant-Map

When `yield-plan next` hands this skill an Apple Kernel/File System CVE row with `stage=unmapped`, do not start the groom matrix yet. The required artifact is a concrete mapping decision, not a panic or exploit attempt.

Map first:
- when several unmapped rows are available at the same priority, prefer named-component rows (HFS, APFS, IOHIDFamily, IOSurfaceAccelerator, mDNSResponder, WebRTC, libxslt, Wi-Fi/File-System rows with named filesets) before generic `component=Kernel` rows, unless the generic Kernel row has a Bugzilla/public bug, cached leaf, diff-image clue, or prior artifact that already narrows the target. Named components are lower-entropy and should produce `target-binary-or-reason` evidence first; generic Kernel rows remain valid fallback, not suppressed;
- derive the likely kernel, kext, or subsystem from the CVE text, `appleworm-mem apple-cves matrix`, local symbols, local source/header names, and release-note wording;
- check `work/variant-kernel/<build>/` for staged kernelcache/KC inputs for the fixed and predecessor builds before declaring the local input missing; if absent, run `bash scripts/macos-kernel-stage.sh` or record `deferred` with that exact blocker;
- PINPOINT the leaf with the size-delta differ (do NOT trust the name-only `_changed_funcs.txt`, which collapses to ~7600 noisy symbols): run `python3 scripts/kernel-func-diff.py <old-kc> <new-kc> 30 [name-regex]`. It `nm -n`s both kernelcaches, sizes each function as the distance to the next TEXT (`t`/`T`) symbol in its fileset entry, and ranks the functions that GREW — a patch adding a bounds check grows the function. That collapses ~7600 → ~14 real candidates. Narrow by the CVE impact: "write kernel memory" → a store/copy leaf (25F80→25F84 isolated `IOGPUResource::replace_backing_bytes` +68 in IOGPUFamily, IOKit-user-client-reachable → pair `iokit-userclient-reach`); "leak/read kernel memory" → a `bzero`/init that grew; "corrupt/UAF" → a release/free path (`IOGPUResource::sharedRelease` +28). `ipsw kernel syms` is NOT a real subcommand; `nm -n` on the fileset is the working address source.
- READ the differ's two output contracts before trusting a row. `# SKIPPED <kext>: no local text symbols (stripped fileset)` means that fileset entry carries only export stubs, so the tool has NO signal there and emits nothing — it is not "no changes". macOS kernelcaches ship `com.apple.kernel` this way, so its ranked-row output is empty for a Kernel-component CVE. That is NOT the end of the lane: every SKIPPED fileset now also gets a `# XNU-CORE EXPORT DELTA <kext>: old=N new=M +A -R` section diffing the KPI export set the stripped fileset still carries, out of the same `nm -n` pass. Read it. `+EXPORT` / `-EXPORT` rows each carry a `#   family <prefix>:` line listing the pre-existing siblings, and a newly exported accessor beside an explicit `*_unchecked` sibling is the signature of a validity check added with an internal bypass — measured on 25F84→25G72: `+_upl_phys_page` `+_upl_phys_page_unchecked`, zero removals, 2 rows of signal against 406 rows of kext noise (`project_xnu_upl_accessor_split_oob_read_anchor_25g72.md`). Treat an added/removed export PAIR as the lead and confirm by disassembling the added leaf; an added-only reading misses widened checks. The trailer `XNU_CORE_UNANALYZED=<0|1>` (exit 2 when 1) says whether a stripped fileset was left uncovered because it carries no symbols on one side of the pair — a `1` is a staging blocker on that pair, not a clean result, and a Kernel row may not be marked `diffed` off a run that printed it. The heavier cstring-set and adrp/add anchor-gap modes are still unbuilt; see `work/overseer-source-requests/2026-08-31-xnu-core-export-and-anchor-gap-diff.md`. Rows prefixed `?` under `# LAYOUT-AMBIGUOUS` had their successor symbol change across the pair, so the delta measures the gap to a moved/inserted neighbour, not the body — treat them as leads to confirm by disassembly (`ipsw macho disass -t <fileset-entry> -s <symbol>`), never as guard-added candidates. Kext rows (IOGPUFamily, IO80211Family, apfs, smbfs, sandbox) keep local text symbols and are the differ's valid domain.
- for Kernel/File System/Wi-Fi rows, valid `needs-diff` evidence should name the old/new build kernelcache directories and the next `ipsw kernel` / `ipsw macho` inspection target, not just the generic Kernel component;
- write `target-binary-or-reason` evidence: `needs-diff` with a concrete binary/component, `deferred` with the missing local input, or `dead` with the reason;
- only run `verify-vm`, panic harnesses, or exploit mutation after a binary/function/trigger path is mapped.

Opposite edge: once a real primitive fires, continue with the groom matrix below.

## 0a. Dead-Oracle Stop Gate (verify-vm STALLED)

The kernel-class oracle on this host is `verify-vm`. When it is STALLED (tart clone fails `utimes(2) Operation not permitted` before guest boot, or any pre-boot clone/stage error), the panic/exploit oracle is DEAD, so a mapped kernel row cannot advance past `needs-diff` into a Gate-0 artifact this cycle. Do not lease, groom, or burn cycles on a kernel row whose only remaining step is a `verify-vm` panic run while the oracle is STALLED. Park it: leave `stage=needs-diff` or `deferred` with the exact blocker (`verify-vm STALLED: utimes EPERM` or `predecessor kernelcache unstaged`), record the park as a durable learn, and pivot the SAME cycle instead of re-leasing the blocked row.

This gate applies BEFORE Section 0's `verify-vm` step (line: "only run verify-vm ... after a binary/function/trigger path is mapped"); mapping is still valid work and should be finished, but the run itself is gated on a live oracle. Opposite edge: if `verify-vm` is HEALTHY (a clone boots), kernel rows remain fully leaseable and this gate does nothing, and a genuinely-diffable kernel row (staged predecessor+fixed kernelcache, arch-validated arm64e) is NOT parked just because the queue is deep.

## 0b. Concrete Pivot Lane (oracle-available userland)

When 0a parks a kernel row (or the escalation queue is dominated by `deferred/BLOCKED_NEEDS_INPUT` kernel rows whose oracle is a STALLED verify-vm), pivot the same cycle to a reachable userland CVE-variant lane whose oracle is a static disasm diff on already-staged inputs, not verify-vm. Prefer, in this order, an unworked `apple-cves leads -status needs-diff` row that is (1) a high-payout class (`sandbox_escape`, `privacy_bypass`/`tcc`, `race_condition` at a privilege boundary, `memory_corruption` in a 0-click/daemon surface), (2) higher `priority`, and (3) backed by a staged diff image (either a live `/System/...` binary present on this host or a `work/variant-diff/old/<build>/...` -> `new/<build>/...` dyld-cache pair). Concrete pivot targets confirmed reachable with staged inputs and no verify-vm dependency:

- `apple-cve-cve-2026-28995-macos-26-5-app-intents` priority=85 class=sandbox_escape -> `/usr/libexec/linkd` (+ AppIntentsRunnerXPCService, LinkServices);
- `apple-cve-cve-2026-43666-macos-26-5-mdnsresponder` priority=65 class=memory_corruption -> `/usr/sbin/mDNSResponder` (0-click network daemon);
- `apple-cve-cve-2026-28924-macos-26-5-sync-services` class=race_condition -> SyncServices + contactsd + TCC framework;
- `apple-cve-cve-2026-28993`/`cve-2026-20632` (Shortcuts file-access XPC / Music privacy_bypass) as further userland fallbacks.

The pivot is not "abandon the kernel row"; it is "spend this cycle where an oracle exists". Re-lease the parked kernel row only after `verify-vm` is HEALTHY again or the missing predecessor kernelcache is staged. Opposite edge: do NOT pivot away from a kernel row that has a LIVE oracle and a staged diff just to chase a userland row; the pivot triggers only when the kernel lane's oracle is dead this cycle.

## 1. Primitive Inventory
Record:
- trigger boundary and sandbox/profile
- corrupted object type, size, zone/kalloc_type, lifetime, free timing
- faulting instruction and whether it is read/write/call
- attacker-controlled fields and repeatability across runs

## 2. Groom Families
Try only groom families reachable from the same attacker context:
- IOSurface properties/OSData and readback
- pipes and pipe-buffer replacement
- Mach OOL memory and OOL ports
- vouchers, ports, and ipc object lifetimes
- kalloc_type-compatible objects
- zone GC / pressure timing

For each row log: setup, size, lifetime, entitlement/profile, result, readback/crash delta.

## 3. Matrix Recipe

For every viable family, write one row before pivoting:

`family=<iosurface|pipe|ool-memory|ool-ports|voucher|ipc-port|kalloc-type|zone-gc>; size=<bytes>; lifetime=<alloc/free/use>; attacker_profile=<sandbox/rootless/entitlement>; setup=<commands>; expected_overlap=<object>; result=<readback|writeback|panic|no-overlap>; artifact=<path>`

Upgrade ladder:

1. Stabilize crash signature across two runs with same faulting instruction and object size.
2. Prove allocation influence: changed groom count changes FAR/object address/timing in predicted direction.
3. Prove controlled bytes reach corrupted slot or adjacent object.
4. Seek readback/writeback through same attacker profile: IOSurface property, pipe buffer, Mach message/OOL echo, fake/dangling port behavior, or observable security state.
5. Only then attempt Target Flag or task-port-equivalent route.

## 4. Upgrade Targets
Prefer observable capability over panic:
- controlled readback of kernel or victim bytes
- controlled write to security-relevant state
- fake/dangling port behavior with receive/send proof
- Target Flag capture from the vulnerable path

## 5. Hard Wall
A wall note needs the matrix results plus root cause: wrong zone, no reachable same-profile groom, immediate quarantine, MTE/MIE-only host artifact, PAC/MIE blocks all useful consumers, or primitive cannot affect any flag/security object.
