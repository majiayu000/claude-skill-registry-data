---
name: coreaudio-hal-setpropertydata
description: Use when hunting a memory-safety bug in the CoreAudio HAL SetPropertyData MIG path (App-Sandbox -> coreaudiod, uid=0) — records the reached leaf, the guarded paths already burned, and the sibling-handler variant analysis that is the live lead.
---

# CoreAudio HAL SetPropertyData (coreaudiod) — component dossier

A distinct-victim, privilege-crossing memcorrupt surface: a sandboxed App-Store-class app sends a MIG `SetPropertyData` message to **coreaudiod** (`/usr/sbin/coreaudiod`, uid=0, universal x86_64+arm64e), which handles it in-process at root. A memory-safety bug in a property handler = sandboxed-app → root crash in a distinct victim. Consolidates the loop's 25F84 RE (lead keys `hal-setpropertydata-audiohald-mig-oob`, `app-sandbox-mach-lookup-hal-setpropertydata-mig-xpc`, `race-toctou-coreaudio-hals-mig-setpropertydata-25f84`) so it is not re-derived, and names the ONE live path.

## Reach (confirmed 25F84 / 25F84 build 530512-byte coreaudiod)

- mach service: **`com.apple.audio.coreaudiod`** (registered in `/System/Library/LaunchDaemons/com.apple.audio.coreaudiod.plist`, `ResetAtClose=true`). NOT `audiohald`. App-Sandbox audio access reaches it (audio is allowed to sandboxed apps via the base profile; a mic-gated property additionally passes `EvaluateSandboxAllowsMicAccess`).
- server dispatcher: **`HALS_Object_SetPropertyData` @ `0x18379ec6c`** — flow `CopyClientByAuditToken -> EvaluateSandboxAllowsMicAccess -> CopyObjectByObjectID -> per-property SetPropertyData handler`. The dispatcher routes on the property selector to one of MANY per-property handlers; each carries its OWN size/count validation.
- client wrapper: `AudioObjectSetPropertyData` in the CoreAudio client (dyld shared cache) marshals the MIG message.

## Known walls (already burned on 25F84 — DO NOT re-run these leaves)

- **PreferredChannelLayout count-overflow is guarded.** The size check is `12 + mNumberChannelDescriptions*20` computed in **64-bit**, so `ndesc=0x40000000` does NOT wrap (`12 + 0x40000000*20` stays huge, guard rejects). Not a 32-bit truncation.
- **Client-side MIG size cap.** `AudioObjectSetPropertyData` with `inDataSize=0x7ffffff8` returns `0x1000000C` **client-side** — the oversized message never reaches the server. A raw over-large `inDataSize` is capped before transit; the server's own 64-bit guard would also catch it. Do not chase "huge inDataSize" via the client API.
- **Race/TOCTOU is guarded.** `__XObject_SetPropertyData` on 25F84 has descriptor-count **equality checks** and **no attacker-mutable second fetch** — no double-fetch window on this exact leaf. Do not runtime-race this leaf.

## The live lead — sibling-handler variant analysis (derive-don't-hardcode)

PreferredChannelLayout is the ONE handler audited and it is guarded. The dispatcher routes to a whole TABLE of per-property SetPropertyData handlers; the bug, if any, is in a SIBLING whose guard is weaker. Derivation rule:
1. From `HALS_Object_SetPropertyData @0x18379ec6c`, recover the property-selector dispatch table (switch/jump-table or the `if (selector==k...)` ladder) and enumerate every per-property handler it calls.
2. For each handler, find the size/count validation before the copy into the property store. Flag any that: computes a size in **32-bit** (truncation), multiplies a client-supplied count without a 64-bit guard, trusts `inDataSize` against a fixed struct without checking a variable-length tail, or `memcpy`s `inData` by a length field distinct from `inDataSize`.
3. The asymmetry vs PreferredChannelLayout (which DOES guard in 64-bit) is the bug: a sibling that skips the same class of check.

## Gate-0 verify (mandatory)

A crash **.ips whose `procName` is `coreaudiod`** (distinct victim, uid=0), faulting inside the SetPropertyData path with a **non-zero FAR in mapped memory** (decode the faulting instruction: `str`=write candidate, `ldr`=read; FAR=0 = NULL-deref DoS = NEG). The sandboxed sender only produces the MIG message; the crash must fire in coreaudiod. Reproduce controlled-write on the non-MTE M2 (§2a).

## The appleworm-mem loop

Record against the consolidated key so siblings compound:
`appleworm-mem observe -lead coreaudio-hal-setpropertydata -surface coreaudio-hal_setpropertydata_<property> -class integer-overflow -method disasm-diff -strategy sibling-handler-variant -outcome <crashed|parsed|hold> [-far 0x... -evidence <ips>]`

Evidence anchors: dispatcher `HALS_Object_SetPropertyData @0x18379ec6c`; client cap return `0x1000000C`; coreaudiod `/usr/sbin/coreaudiod` (25F84, 530512 bytes); lead manifests under `work/leads/*hal*setpropertydata*` and `work/leads/*coreaudio-hals*`.

## Sibling audited — acom Composition = SIGABRT recoverable-DoS, NOT memcorrupt (2026-07-17, do NOT re-chase as a bug)

`kAudioAggregateDevicePropertyComposition` ('acom') SetPropertyData: uid=501 App-Sandbox sends a CFArray where a CFDictionary is expected -> server `HALS_Object_SetPropertyData_DPList` -> **crash in coreaudiod (pid, uid=0, distinct victim)**. Looks like a type-confusion win, but the IPS (`coreaudiod-2026-07-17-121126.ips`, 25F84) is **EXC_CRASH/SIGABRT (std::terminate), NOT EXC_BAD_ACCESS** — no FAR, no vmRegionInfo. Faulting frame = `OS::CF::DictionaryBase<__CFDictionary const*>::GetValueForKey<Array>`: the TYPED C++ CF accessor **enforces** CFDictionary and calls std::terminate on a CFArray. The abort IS the type check — the "no CFGetTypeID gate" reading is wrong. coreaudiod auto-restarts (ResetAtClose) => **recoverable DoS => NEG** (TL;DR#7), do-not-submit. LESSON: a coreaudiod SIGABRT from an `OS::CF::` typed accessor is a caught type-mismatch (clean abort), never a memory-safety primitive — check `exception.type` (must be EXC_BAD_ACCESS with a non-zero FAR) before banking a coreaudiod crash as memcorrupt. Variant analysis continues on OTHER dispatch-table siblings (PreferredChannelLayout=64-bit-guarded, IOProcStreamUsage=clamped, acom=typed-terminate-DoS all cleared).

## Sibling audited — HALS_Tap base-class SetPropertyData clean (2026-07-23, do NOT re-chase)

`HALS_Tap::SetPropertyData @0x183f61ff8` (25F84 runtime, live lldb disasm, 2644-byte body) read end-to-end. Internal object-list bookkeeping is self-contained (no attacker-supplied count feeds a multiply/alloc); the Name-property handler does a bounds check on the supplied size and throws a clean `CAException` (via `pacda`-signed vtable, `__cxa_throw`) on mismatch — a caught C++ throw, not a memory-safety fault. TCC-gated selector branch present (tdsc) but gated correctly. Unhandled selectors fall through to the shared `HALS_Object::SetPropertyData` base handler (already covered by other sibling passes). No integer-overflow or OOB primitive. Siblings now cleared: PreferredChannelLayout (64-bit-guarded), IOProcStreamUsage (clamped), acom (typed-terminate-DoS), HALS_Tap base (clean/typed-throw). Remaining unaudited dispatch-table entries: HALS_MetaSubTap-specific overrides (if any beyond base), and any Aggregate/Subdevice-specific property handlers not yet enumerated from the `0x18379ec6c` jump table.
