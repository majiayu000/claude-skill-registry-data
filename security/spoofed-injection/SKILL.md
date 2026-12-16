---
name: spoofed-injection
description: >
  Hunt the trust-boundary class where a component accepts a SPOOFABLE identifier or attacker-authored
  frame/message as authoritative: PID / audit-token / mach_host_self / SecTaskCreateFromSelf-based
  auth, spoofed wireless/BT/USB frames parsed as trusted, XPC message source spoofing, and
  format/command/scheme/header INJECTION where attacker bytes become control (a dispatched URI, a
  smuggled header, an injected argv/SQL/format string). The observable effect — the privileged action
  firing on spoofed input, or the injected command/URI taking effect — IS the artifact. Grounded in
  the NAN/AWDL frame-injection surface and the CLAUDE.md self-assessed-auth flags.
---

# spoofed-injection

## 1. Invariant

**A security decision or a parser trusts an input the attacker can forge: an identity that is self-asserted (PID/token/`mach_host_self`/`SecTaskCreateFromSelf`), a frame/message that is attacker-authored but treated as coming from a trusted peer, or a string field that crosses from data into control (URI/command/header/format).** The bug is treating spoofable/attacker data as authoritative.

Two sub-shapes: (A) SPOOFED IDENTITY/SOURCE → a privileged path runs for an unauthorized caller; (B) INJECTION → attacker data is interpreted as control.

## 2. WHERE it recurs — deriving candidates

Shape A — spoofable auth/source:
- `SecTaskCreateFromSelf` (self-assessment = bypassable), `mach_host_self()` accepted as proof, **PID-based** auth (`*_get_pid` then trust — PID reuse / not the audit token), or an entitlement read from the CALLER's own claim. Flag any auth helper that does not use `xpc_connection_get_audit_token` + a kernel-attested check.
- Attacker-authored RADIO/BUS frames parsed as trusted peer state: NAN/AWDL action/beacon/SDF attributes, BT L2CAP/AVDTP/OBEX, USB descriptors, where the RX parser treats a field (count/length/type) as authoritative with no validation vs the wire remainder (the NAN NDC inner_count-with-no-bound shape).
- XPC handlers that accept a connection without `shouldAcceptNewConnection:` entitlement/audit-token gating, or that trust a dictionary field naming the "client".

Shape B — injection:
- A string field → URI/scheme dispatched via LaunchServices, a shell/argv built with attacker bytes, an SQL/predicate built by concatenation, a `printf`-family format taken from input, an HTTP/RPC header assembled from attacker data (smuggling), a filename → format string.

Derive by: for auth — grep `SecTaskCreateFromSelf`, `*_get_pid`, `mach_host_self`, `processIdentifier`, and audit-token-ABSENT entitlement checks. For frames — find RX parsers where a length/count/type field is used without a `cmp` against remaining bytes. For injection — trace attacker string fields into `LSOpen`/`NSTask`/`exec*`/`NSPredicate`/`sqlite3_exec`/`*printf`/header builders. Diff N↔N+1: a newly-added audit-token check / frame bound / scheme allowlist is the confession.

## 3. Reach + caller trace

State who can forge the input and across what boundary (a local process for PID/XPC spoof; an RF/USB/BT peer for frames; the document/message author for injection). Static reach is not reach (§11): for radio/bus frames you MUST get a runtime panic/log line from the privileged side with attacker bytes (a userland dylib that also parses the frame crashing in your shell is NOT the kernel/daemon path) — see the NAN reach wall (frames dropped by DEXT/firmware before the kernel parser). Build the real injector.

## 4. VERIFY (Gate-0)

- Spoofed identity/source: issue the call as the UNauthorized caller and show the privileged action's OBSERVABLE effect (state mutated the caller can't otherwise mutate / data returned). Reached-but-aborted (selector dispatched, returns zeros/late error) is NEG.
- Frame: capture the privileged-side artifact (panic IPS with the parser on the faulting thread, or a kernel/daemon log line) proving attacker bytes reached the leaf.
- Injection: show the injected URI dispatched / command executed / header smuggled, visually or via captured side-effect (not a return code).
Record `observe -outcome crashed|leaked` as fits; `-novel` only with the artifact.

## 5. Impact / walls

- Spoofed-auth → privileged action or sandbox escape: **Tier-A/B**. 0-click radio-frame memory-safety with kernel reach: **Tier-S**. Scheme/URI dispatch: often **Tier-D** after §10 (user can `open` most schemes).
- WALL: the check actually uses the kernel-attested audit token / entitlement (correctly gated). WALL: frame dropped before the privileged parser (no runtime artifact = static-only = HOLD, do not submit). WALL: the "injected" URI/file is reachable via public `open` already (§10 zero net capability). WALL: HMAC/signature authenticates the frame/auth_data (the AEA MITM-swap dead end).
