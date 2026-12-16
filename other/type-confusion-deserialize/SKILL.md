---
name: type-confusion-deserialize
description: >
  Hunt type confusion in deserialization / dynamic dispatch: an object's CLASS or TYPE is taken from
  attacker-controlled input and trusted, so a value of one type is used through code expecting another
  (different ivar layout, vtable, or union member) → controlled read/write or call. Covers
  NSKeyedUnarchiver / NSSecureCoding decode paths that downcast without isKindOfClass, plist/archive
  decoders that honor an attacker class tag, ObjC isa confusion, C union/tag confusion, and
  CF/NS bridging where a CFTypeID is assumed. Grounded in the BlastDoor / sharingd initWithCoder
  surface and the plist-UID/object-graph hardening in 26.x.
---

# type-confusion-deserialize

## 1. Invariant

**A decoder reads a type/class/tag from the input and instantiates or casts to it, then uses the object through an interface that assumes a DIFFERENT type — so attacker bytes are interpreted as a pointer, length, vtable, or selector target they were never validated to be.**

Pure logic→memory class. The artifact is a crash with a controlled faulting value (PAC fail on a forged isa, read/write through a confused ivar) or a captured leak; apply §9d to separate controlled-write from NULL/wilderness DoS.

## 2. WHERE it recurs — deriving candidates

- **NSSecureCoding gaps**: `initWithCoder:` that calls `decodeObjectForKey:` (NOT `decodeObjectOfClass:forKey:`) then USES the result before an `isKindOfClass:` check — or checks the wrong/loose class. The secure path passes an explicit allowed-class set; the bug is the decode that trusts the archive's class. Enumerate every `initWithCoder:` reachable from an attacker archive (iMessage/BlastDoor, sharingd/AirDrop, pasteboard, XPC dictionaries, saved-state). Disasm tell: `objc_msgSend$decodeObjectForKey:` whose result flows into a typed method with no intervening `isKindOfClass:`/`decodeObjectOfClass:`.
- **Attacker-honored class tag**: keyed-archive `$class` / plist `CF$UID` object graph where the decoder maps a name → class and allocates it. 26.x hardened plist UIDs (blocked, depth/width caps) — find the decoder that still resolves an attacker class or a setter that stores the decoded object into a strongly-typed ivar without a guard.
- **Polymorphic dispatch on a type field**: a parser with `switch(type){...}` that uses one branch's struct layout for another type's bytes (union/tag confusion), or indexes a handler/vtable table with an unbounded attacker type id.
- **CF/NS bridge assumptions**: code that assumes `CFGetTypeID(x)==ExpectedID` because an earlier field "should" make it so, then calls type-specific APIs.

Derive by: grep the attacker-reachable decoders for `decodeObjectForKey:` vs `decodeObjectOfClass:forKey:` (the former without a post-check is the lead), and for `switch`/handler-table dispatch on a field that also selects a struct cast. Diff N↔N+1: a newly-added `isKindOfClass:` / allowed-class arg / type assert in N+1 is the confession the N path was confused.

## 3. Caller trace + reach

Confirm the confused object is REACHED with attacker bytes across the trust boundary (the archive/plist/XPC dict the attacker authors), not an internal Swift bridge copy (the `Array<UInt8>._bridgeToObjectiveC` / `Data.__unconditionallyBridge` trap — that is Swift's own copy, not a parser primitive; decompile to confirm the real decoder path). ObjC dispatch hides callers from `bl`-grep — use selref/classref (Ghidra) or the `objc_msgSend$sel` stub callers (§9c).

## 4. VERIFY (Gate-0)

Author the archive/plist/message that supplies the confused type. Drive the real decode in-process. Artifact: a crash whose faulting value is attacker-derived (forged isa → PAC fail on the adjacent slot, or a read/write through the confused field with input bytes in the "what"/address), OR captured bytes proving an out-of-type read leak. FAR=0 / constant value = NULL-deref DoS = NEG. Record `observe -outcome crashed` (or `leaked` for a disclosure) `[-novel]`.

## 5. Impact / walls

- Controlled type confusion in a 0-click decoder (BlastDoor/sharingd) = **Tier-A/S**. Same-process saved-state = lower.
- WALL: `decodeObjectOfClass:` / `requiresSecureCoding=YES` with a tight allowed set + post `isKindOfClass:` = correctly gated, abandon. WALL: the confusion only reaches Swift internal bridging, not the parser. WALL: setters are plain ivar stores with no type-specific use downstream (no confused dispatch) — no primitive.

## 6. CFPreferences / global preference type confusion

A related class: code reads a global preference with `CFPreferencesCopyValue` / `CFCopyAppValue` and assumes the returned `CFTypeRef` is an array, dictionary, or number without checking `CFGetTypeID`. The preference value is attacker-writable from the same user context (e.g., `defaults write`), so the type assumption crosses a trust boundary.

### Pattern

- Preference key is documented to accept an array (e.g., `AppleLanguages`, `AppleLocale`) but the parser/consumer sends collection selectors (`-count`, `-objectAtIndex:`) to the returned value unconditionally.
- Writing a string, number, or null instead of the expected array causes an unrecognized-selector crash or null-pointer dereference inside a higher-privileged or more sensitive process (AppKit, IconServices, LocalAuthentication, ViewBridge).

### Detection heuristic

1. Find `CFPreferencesCopyValue` / `CFCopyAppValue` calls for keys typed as arrays/dictionaries.
2. Confirm the caller uses the result through a typed interface (`CFArray`, `NSDictionary`, `NSArray`) without a `CFGetTypeID` / `isKindOfClass:` guard.
3. Check whether the key is writable by the same UID that triggers the consumer (i.e., a local attacker can set it via `defaults`).
4. Diff N↔N+1: a newly-added `CFGetTypeID` check or `CFArray` cast is a confession of the bug class.

### VERIFY (Gate-0)

Use `defaults write -g <key> <wrong-type-value>` (or the `.GlobalPreferences.plist` equivalent), then launch the consumer process and capture the crash IPS. The faulting thread should show the confused selector dispatch (e.g., `-[__NSCFString count]`).

### Impact / walls

- Local DoS is the common outcome (CVE-2025-24199, NSRemoteView.md regression, LocalAuthentication ViewBridge variant).
- Higher impact is possible if the confused object flows into authorization decisions or is passed across a privilege boundary before the crash.
- WALL: the consumer validates the type before use.
- WALL: the preference key is protected (requires root/entitlement to modify).

### Evidence anchor

CVE-2025-24199 / NSRemoteView.md: `AppleLanguages` is expected to be an array. Writing a string or `\0` element causes `+[NSLocale(NSLocale_LanguageExtras) __effectiveLanguageForBundle:]` to send `-count` to an `__NSCFString`, producing a null-pointer dereference in AppKit/IconServices and a DoS in LocalAuthentication's ViewBridge prompt.
