---
name: iokit-userclient-reach
description: Use when reaching a CLASSIC in-kernel IOKit user client (IOServiceOpen + IOConnectCallMethod selectors) and deciding whether a selector is genuinely walled or just needs setup — the return-code decoder, gate characterization (entitlement wall vs state-gate vs single-opener), the state-gated init sequence, and the reachable-selector bitmap. Counters folding a reachable IOKit bug at the first kIOReturn error (GATE 0c). NOT for DriverKit DEXT user clients — those are AMFI-gated, see device-served-parser.
---

# IOKit user-client reach — characterize the gate before you call it walled

An IOKit external-method selector returning an error is almost never a hard wall. Before you record "dead / gated / unreachable" (GATE 0c: that verdict is UNTRUSTED until proven as hard as a WIN), characterize WHY it refused you — there are distinct post-open causes with distinct actions, and folding a reachable bug at the first `kIOReturn*` is the exact early-quit failure this skill exists to prevent.

Scope: CLASSIC in-kernel IOKit user clients — IOKit families/kexts (IOSurface, IOGPU/AGX, IOHIDFamily, IOAudio, AppleKeyStore, hardware accelerators) reached from `uid=501` or an App-Sandbox app via `IOServiceOpen` + `IOConnectCallMethod` / `IOConnectCallScalarMethod`. NOT DriverKit DEXT user clients: those are AMFI-gated (`com.apple.developer.driverkit.userclient-access`), unreachable from sandbox AND unsandboxed `uid=501`, and only device-served data gets in — a different surface, see `device-served-parser`.

## Enumerate the reachable set FIRST — which classes even open

Before you probe selectors on a named service, map which user-client classes accept `IOServiceOpen` AT ALL from your position (sandbox / `uid=501`): match `IOServiceMatching("IOService")`, iterate every registered service, `IOServiceOpen` each, record the ones that succeed. That is the lobby map; the litmus below is per-room. Three failure modes make this map silently wrong:

- **Sweep ALL connection types, not just type 0.** A driver vends different user-client classes per `type` argument, so a type-0-only sweep undercounts the reachable set several-fold. One measured enumeration from a standard app-sandbox container: `type 0` opened 6 objects / 5 classes, but sweeping connection types reached **17 driver classes / 71 distinct UC objects** on the same device. A "not reachable" verdict from a single-type sweep is a build-bounded HOLD, never a reach wall.
- **Tag every reach row with platform + build (typed field, not prose).** The reachable set, its paths, and per-type acceptance are platform- and build-specific: an iOS container-sandbox enumeration (e.g. A18 / iOS beta) does NOT carry to macOS App-Sandbox or to another build. An untagged reach claim suppresses nothing — re-measure on the target platform+build before trusting it (mirrors the "Structured signals, not substring matching" HARD RULE and the build-bounded-HOLD rule).
- **Direct-open wall ≠ reach wall — check the framework-mediated path.** A class that refuses direct `IOServiceOpen` is often still reachable because a framework (ImageIO, CoreML, Metal, AppleAVD, CoreVideo) opens the user client on your behalf and forwards your bytes; the two paths frequently coexist and the framework path works where direct open is denied. Drive the service through its framework entry point before recording unreachable (GATE 0c).

A reachable-but-unaudited class found this way is an open `research-intel` lead (so it cannot rot per "Deferred concrete primitives rot"), not a closed row.

## Reachability-first litmus — "it opens" ≠ "it is reachable"

A successful `IOServiceOpen` reaches the lobby; every interior selector has its own lock. Before reversing a single instruction of a handler, probe the EXACT target selector with junk/minimal input and read its return code. Enumerate collect-first: snapshot the full `ioreg` / registry name list BEFORE probing — touching a service can mutate the live registry mid-walk and silently truncate your iterator, giving a map that looks complete but covers a fraction of the surface.

## Return-code decoder (the failure KIND tells you if the door is worth time)

Call the selector with empty/minimal args and read the return:
- `kIOReturnBadArgument` (0xe00002c2) on junk input = **GREEN LIGHT**. Dispatch reached the handler body and the handler PARSED your bytes — that is the whole prerequisite for it to hold a bug. A page of BadArgument selectors is a to-do list of parsers to reverse, not a wall.
- `kIOReturnUnsupported` (0xe00002c7) = gated by state / mode / method-level check — maybe reachable AFTER setup (see state-gated init).
- `kIOReturnNotPrivileged` (0xe00002e2) at OPEN = entitlement wall (characterize it below; then ask the confused-deputy question).
- `kIOReturnExclusiveAccess` (0xe00002c5) / busy = single-opener held — nothing to do with entitlements (below).
- `kIOReturnNoDevice` (0xe00002c0) / not-attached = hardware absent on this host.
- A selector that trivially SUCCEEDS on empty input usually did LESS interesting work than one that rejected you. The rejections are the leads.

## Classify the gate by its FAILING branch, not by probing

Empirical probing can't always separate the causes; the deny-branch disassembly can. Read the branch that produced the refusal:
- Loads a capability STRING and `bl _strcmp` / `bl _IOUserClient*Entitlement*` / `IOTaskHasEntitlement` against it → ENTITLEMENT WALL. No input crafting reaches the far side. Record "gated by entitlement X, out of scope for this caller" and move — UNLESS a deputy opens it for you (below).
- Loads a value and compares to a BARE CONSTANT (`subs w8, w8, #0x…`, `cmp w8,#…; b.ne`) with no string → STATE / SETUP GATE. A light switch, not a lock: find which OTHER code path WRITES that flag — that write is your prerequisite selector. Do not skip the real parser surface behind it.
- Tests something derived from YOUR input → SATISFIABLE. You are already in; craft the input.

## State-gated init sequence — "returns an error" usually means UNINITIALIZED, not safe

The single biggest false-wall on stateful / hardware-backed clients (GPU/AGX, accelerators, keystore). The interesting selectors check a ready flag at some client-object offset (e.g. `[client + 0x100]`) and bail until an init handshake flips it. The gate is UPSTREAM of the handler and INVISIBLE in the handler's own disasm — you can reverse a beautiful unchecked-length copy and it will return an error forever because you never ran the setup dance. Before trusting ANY negative result: replicate what the user-space framework does at startup (create the device/context, register the shared buffer / IOSurface, set up the submission queues) to flip the flag, THEN trigger. Derive the sequence from the framework's own calls (`sample` / `dtrace` the legitimate client, or read its `IOConnectCall` order), never guess.

## Reachable-selector bitmap (collapse a 100-selector audit to the few)

Many gated user clients funnel every op-ID through ONE gate helper doing `(BYPASS_MASK >> opID) & 1` against one hard-coded 64-bit constant: bit i set = op-ID i reachable by the unentitled caller. Recover the constant, list its set bits (popcount is the sanity check — a wild popcount means you grabbed the wrong constant), and you have the exact reachable set before calling anything. On ARM64 the mask is built in 16-bit chunks (`mov x9,#…` / `movk x9,#…,lsl #16` / `movk …,lsl #32`) — `movk` REPLACES a field, it does not OR; fold it with a script, never by eye (a hand-fold silently decodes a phantom op-ID). Then cross-check the static decode against a dynamic sweep (call every op-ID, record which pass the gate): they MUST agree, and a disagreement is itself a finding — a second gate condition (a state check, or a different mask on another path) you haven't modeled.

## The gate's own bounds check can BE the bug (signed-index)

At the dispatch/capability index check, ask three questions: is the compared op-ID/index SIGNED? are BOTH ends checked? is the boundary inclusive/exclusive correct? If the op-ID is signed and only the upper bound is tested (`if (op < N)`), a NEGATIVE op-ID passes and indexes BEFORE the table → the misindexed slot (an adjacent privileged handler object, or a called function pointer) is the finding — OOB read up to control-flow. One `(unsigned)` cast is the whole fix; it reads perfectly in English and survives review after review.

## Single-opener lock — confirm you can OPEN before reversing any handler

A service can be single-opener, held exclusively by a system daemon since early boot; your open returns `kIOReturnExclusiveAccess`, so NO per-selector handler is reachable regardless of gating (the bitmap is irrelevant when you can't get a connection). Keep the three post-open unreachability causes separate: (a) selector entitlement-gated, (b) selector state-gated, (c) can't-open-at-all. If single-opener-and-held, hunt a path where the holder releases it (daemon-restart race, a code path that opens a fresh instance) or move on — do not reverse a handler map you can never call.

## Confused-deputy reachability — a wall to YOU directly may be open via a deputy

On `kIOReturnNotPrivileged`, don't cross the surface off. Ask: is there a privileged daemon that accepts unprivileged requests and performs the gated action with ITS entitlement — opening a caller-named service and handing you the connection, or doing a privileged op at an attacker-influenced path? That borrows reach with zero memory corruption. See `privileged-sink-gap`, `spoofed-injection`.

## Reach proof (this skill proves REACH, not the bug)

The artifact this skill is responsible for is REACHABILITY — the prerequisite the static-only rejection cost us: the target selector reaches the real handler body with attacker-controlled bytes on the shipping target. That is a `BadArgument` / parse originating in the privileged handler (not the dispatch stub), OR a dtrace/log line showing the kext ran the leaf on your bytes, OR the state-gated flag flipped and the selector now executing. It is a HOLD / reach artifact, NEVER a submission by itself. Once reach is proven and a memory-safety primitive fires, hand to `kernel-groom-matrix` (post-primitive grooming) / `crash-to-controlled-primitive` (crash decode), and run panic-class triggers ONLY in a VM (`tart-vm-isolation`), never on the bare host.

## Evidence anchors (real, not the lab's fictional constants)

Methodology derived from the MacSec kernel-lab corpus (ch. 02/03/15/19); the return codes and disasm fingerprints are general, the lab's specific constants are illustrative only. Real APPLEWORM IOKit instances this method governs: IOHIDLibUserClient queue-token UAF (submitted), IOSurfaceAccelerator, DCPDPDeviceProxy AUX writes, AMFI UserClient per-fault-codesign (vuln31 — a real "looks-like-a-bypass, isn't" wall), and the `iokit_uid501_kernel_surface` attack-surface map (a LIVE lead in known-walls). Those `project_*` memories are the per-component dossiers; this skill is the reusable reach METHOD across all of them — recall the dossier, apply the method.

## Known walls

- DEXT ≠ classic IOKit. DriverKit user clients are AMFI-gated (userclient-access), unreachable from sandbox and uid=501; only device-served data gets in. Do not apply this skill to a DEXT — see `device-served-parser`.
- Entitlement-STRING wall = out of scope for this caller (not a bug), unless a deputy opens it.
- Single-opener-held with no release path = wall; record it, don't reverse the unreachable handler map.
- Reaching a selector is NOT a finding. A BadArgument green light is a HOLD (parser reached), never a submission — the memory-safety artifact still has to fire per Gate 0.
- Recoverable DoS / defensive panic on a reached selector = NEG (`known-walls`).

## The loop

Before: `appleworm-mem recall` for the target family's walls, then `appleworm-mem lease` the user-client lead. Per selector probed: `appleworm-mem feedback action …` (typed action) then `… observation` with the return code as the oracle result. On proven reach: `appleworm-mem observe -lead <slug> -surface iokit:<family> -strategy reach-<return-code|gate-class> -outcome <parsed|hold> -note "<selector + return code + gate class + setup needed>"`. On a real wall: `appleworm-mem learn -surface iokit:<family> -claim "<which cause: entitlement-string X / single-opener held by Y / state-gate needs selector Z>"` so the next hunt resumes instead of re-probing cold.
