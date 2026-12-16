---
name: xpc-entitlement-audit
description: Audit XPC/NSXPC entitlement helpers for coarse-reuse bugs where an operation-label parameter is decorative and multiple protected methods collapse to a single entitlement.
---

# XPC entitlement coarse-reuse audit

## Invariant

A helper that takes an operation label or selector name as an argument must use that argument to choose which entitlement it checks. If the label is used only for logging/error strings while every caller checks the same entitlement, any process that holds that single entitlement gains every protected capability.

## Derive-don't-hardcode

1. Identify the XPC listener's entitlement helper(s). Common naming patterns: `_entitledForLabel:`, `_checkEntitlement:forOperation:`, `_verifyEntitlement:action:`, `_entitlementForSelector:`, `_clientHasEntitlement:label:`.
2. Disassemble the helper and record every entitlement string it actually passes to `valueForEntitlement:`, `hasEntitlement:`, `cuValueForEntitlementNoCache:`, etc.
3. Find every XPC method that calls the helper and extract the label/selector string it passes.
4. Build a table: `operation_label -> entitlement_string`.
5. If the table collapses to one entitlement for multiple labels, flag it.
6. Find any sibling method that bypasses the helper and checks a separate entitlement (e.g., `RegenerateSelfIdentity` using `com.apple.rapport.RegenerateIdentity`) — that proves the codebase already has the finer-grained pattern and the helper is the oversight.

## Gated-vs-ungated differential

The intended design: each operation label maps to a distinct entitlement so callers get least-privilege access. The bug: the helper ignores the label, so every caller gets the union of all privileges protected by the helper.

## Trigger surface / reach

Any daemon that vends an NSXPC/Mach service and uses a shared entitlement helper for multiple methods. High-value targets:
- `rapportd` (`com.apple.rapport`, `com.apple.CompanionLink`, etc.)
- `sharingd` (`com.apple.sharingd`)
- `secd` / `accountsd` / `cloudd`
- `bluetoothd`
- `mobileactivationd`

Reach is through the XPC service; the attacker must either hold the coarse entitlement (compromised entitled process) or find a confused deputy that forwards an unprivileged request into the helper.

## Gate-0 Verify

The artifact must show over-permissioning, not just unentitled rejection:

1. Static: disassembly of the helper and callers showing the label flows only into a log/error string, while the entitlement string is constant.
2. Runtime: a process that holds the coarse entitlement successfully invokes a method that should require a finer-grained entitlement (e.g., identity injection/deletion, diagnostic command, assertion activation).
3. Observable side effect: the daemon mutates state that the coarse entitlement should not allow (new keychain row, deleted identity, configuration change, etc.).

Oracle: load a signed dylib into an already-entitled process or use a signed test binary with the coarse entitlement; capture the daemon's acceptance and the resulting state change.

## Known walls

- The helper may legitimately be a wrapper that only one method uses; coarse-reuse requires **multiple** labels mapping to the **same** entitlement.
- A separate entitlement may exist but be enforced at connection-accept time (`shouldAcceptNewConnection:`), not per-method. Record which gate is missing.
- Some methods may be intentionally admin-equivalent; look for the sibling finer-grained method as the counter-example.
- Do not confuse with connection-accept gates that return YES unconditionally — that is a different bug class (recorded separately in `project_rapportd_2026_05_12.md`).

## The appleworm-mem loop

Record a successful finding:
```bash
./bin/appleworm-mem observe -lead <slug> -surface <daemon> -strategy xpc-entitlement-coarse-reuse -outcome leaked \
  -note "<helper> ignores <label>; <N> labels map to <entitlement>; <method> succeeded and mutated <state>"
```

Record the reusable heuristic:
```bash
./bin/appleworm-mem learn -surface <daemon> -claim "<helper> takes label but always checks <entitlement>; map every caller label->entitlement and test from entitled process" -validated
```

## Evidence anchor

`rapportd` macOS 26.5.2 (25F84): `-[RPDaemonXPCConnection _entitledForLabel:error:]` at arm64e `0x100051760` checks only `com.apple.rapport.Client` for `AddOrUpdateIdentity`, `GetIdentities`, `removeSessionPairedIdentity`, `removeAdHocPairedIdentity`, `DiagnosticCommand`, etc. `RegenerateSelfIdentity` bypasses the helper and directly checks `com.apple.rapport.RegenerateIdentity`, proving the intended pattern existed.
