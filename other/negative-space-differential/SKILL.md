---
name: negative-space-differential
description: Hunt omission bugs — the leaf that skips a check its siblings enforce — across XPC/MIG interfaces, parsers, entry points, dispatch tables, and consent/entitlement gates. Load before any dead/hardened/NEG verdict on a surface with sibling leaves.
---

# Negative-space / omission differential

## Invariant

The highest-value logic bugs are **negative space**: a leaf that looks innocent because the defect is a check it did NOT make, not a dangerous construct it did make. Positive-space hunting — sink scanners, fortify-density, variant-diff, length-trust audits — matches the PRESENCE of a bad pattern and is structurally blind to an absent guard. You find an omission only by comparing a leaf to its siblings: enumerate the whole family, locate the guard most siblings enforce, and the sibling that omits it is the bug.

## Why this is a project-wide reflex, not one surface

Every surface with repeated leaves has this shape:
- **XPC/MIG interface** — one selector among ~N skips the access-specifier / entitlement / audit-token re-check the others call (hotd0g: `resolveBookmarkData:` vs `resolveFilePath:workflowID:` gated on `allowFileBookmarksAccess`).
- **Parser / decoder** — one field handler among many trusts a count/length/offset without the `bLength`/`wTotalLength` cross-check its siblings perform.
- **Daemon entry points** — one routine authorizes against the ACL/owner while a sibling of the same family does not (CVE-2026-84556: the probed unlock gate enforced; `ucsp_server_changeAcl` did not).
- **Dispatch table / switch arms** — one opcode/case omits the bounds or state check the rest share.
- **Intra-statement sibling-field swap** — a serializer copies LEN_A but advances the cursor by sibling LEN_B (CVE-2026-28972 `key_sp2msg`: `dst.ss_len` copied, `src.ss_len` advanced); the copy looks correct, the omission is the symmetric operand.
- **Entitlement / consent gates** — one code path to a protected resource lacks the gate the GUI/normal path has.

## Procedure

1. **Name the family.** Enumerate ALL siblings of the leaf you are looking at — every selector on the interface (`class-dump`), every field handler in the parser, every entry point of the daemon, every arm of the dispatch. Do not stop at the first/obvious one.
2. **Find the shared guard.** Identify the check the MAJORITY of siblings enforce (an `if (!allow*)` / entitlement query / audit-token re-derivation / `cmp count,limit` / consent prompt). That guard is the surface's own statement of what belongs.
3. **Compute the omission set.** The sibling(s) that reach the same sink/capability WITHOUT the shared guard are P0/P1 leads. The guarded siblings are your proof the check belongs on the omitting path — the differential a positive-space scanner cannot produce.
4. **Confirm reach and that the guard is load-bearing.** The omitting leaf must be reachable across a real boundary, and the guard must actually gate the sink (not a cosmetic early-return). Re-disassemble on the shipping build.

## Negative-verdict discipline

A `dead` / `hardened` / `NEG` verdict on a multi-leaf surface is INVALID until the omission differential ran over the full sibling set. "I drove the obvious method and it was gated" is the exact miss that shipped hotd0g. The wall-record (b) `classes-not-attempted` must state that the omission differential was run and name the enumerated sibling family; otherwise the verdict is a build-bounded HOLD, not dead.

## Known walls / anti-patterns

- A single-leaf probe is not a surface audit. One gated method says nothing about its 69 siblings.
- An integrity blob (HMAC/signature) on the input is not a guard unless you prove it is checked on THIS leaf; omitting leaves often keep a valid blob while trusting the attacker-chosen fields around it.
- Codegen churn can make a guard look absent in a diff; re-disassemble the actual leaf, do not trust the differ (cf. `benign-codegen` false negatives).

## Evidence anchor

- **hotd0g** (siriactionsd `com.apple.siri.VoiceShortcuts.xpc`, public 0-day 2026-12): `resolveBookmarkData:` mints an `FPSandboxingURLWrapper` sandbox extension without the `allowFileBookmarksAccess` gate its sibling `resolveFilePath:workflowID:` enforces. APPLEWORM enumerated the deputy and hunted an adjacent selector but never ran the omission differential across the ~70 selectors.
- **CVE-2026-84556** (macOS 27, Keychain Access): `auth-bypass` ran five passes driving the unlock gate with a wrong password and never touched the ungated `ucsp_server_changeAcl` sibling. Omission, not a bad construct.
- Cross-reference: `auth-bypass` (auth-gate instance), the `capability-deputy.intersection` census lead routing, and `deferred-metadata-trust-inversion` (a check/use ordering cousin).
