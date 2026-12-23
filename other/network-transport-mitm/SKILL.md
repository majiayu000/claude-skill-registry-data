---
name: network-transport-mitm
description: Use when auditing whether a shipping Apple client (Security/Network.framework/CFNetwork/boringssl consumers, system daemons) accepts a forged, mis-chained, wrongly-named or downgraded TLS/transport session from an attacker in a privileged network position.
phase: hypothesis-generation, hypothesis-validation
win_class: tls-mitm, trust-evaluation-bypass, protocol-downgrade
entrypoint_types: network-daemon, tls-client, nsurlsession, network-framework
trusted_fields: state, type, length
chains_with: auth-bypass, negative-space-differential, xnu-source-audit
gate_artifacts: client-side trust-decision log, attacker-proxy transcript, plaintext readback
target_flag_applicability: not_applicable
default_oracle: attacker-controlled TLS proxy transcript + victim-process trust-decision log (same run, with a rejecting baseline)
negative_policy_traps: loopback-attacker-supplied, same-process-self-boundary, user-clicked-through-warning, recoverable-dos
---
# Network transport MITM (TLS trust / downgrade)

Kind: class skill. Complements `auth-bypass` (which owns SRP/PAKE/RFB/pairing handshake state machines); this skill owns certificate/trust/negotiation validation on transport clients. If the bug is a credential handshake in a daemon, use `auth-bypass`.

## Invariant

A client that is documented to authenticate its peer must reject any session whose certificate chain, hostname/identity binding, pin, revocation/CT policy, or negotiated protocol/cipher does not satisfy that client's own policy. The bug is a reachable path where a trust decision returns success without the check having run, or where the check ran against something other than what is then used (stale result, wrong object, wrong host, fallback to weaker negotiation).

## Derive-don't-hardcode

Find the validation leaf from the shipping binary, not from the advisory wording:

1. **Enumerate trust consumers.** In the target build's dyld shared cache and `/usr/libexec`, list callers of the verify/trust leaves: boringssl `X509_verify_cert`, `SSL_get_verify_result`, `SSL_CTX_set_custom_verify` / `set_verify` callbacks, `SSL_set_tlsext_host_name`, `X509_check_host`/`X509_VERIFY_PARAM_set1_host`; Security `SecTrustEvaluateWithError`, `SecTrustEvaluate`, `SecTrustSetAnchorCertificates`, `SecPolicyCreateSSL` (is the hostname argument non-NULL?), `SecTrustSetExceptions`; Network.framework `nw_parameters_set_*verify*`/`sec_protocol_options_set_verify_block`; CFNetwork/NSURLSession `didReceiveChallenge` default handling; pinning tables (`NSPinnedDomains`, SSL pinning in system daemons).
2. **Classify each verify callback by return semantics.** A custom verify block/callback is a P1 lead when any path calls the completion with `true` without consulting the trust result: error code treated as success, `OSStatus`/`SecTrustResultType` confusion (`kSecTrustResultUnspecified` vs `Proceed` vs `RecoverableTrustFailure`), result read from a prior connection, or the block is invoked and ignored.
3. **Negative-space differential** (`negative-space-differential`): among sibling clients of one library (every daemon that builds a `SecPolicy`/`sec_protocol_options` itself), find the one that omits the hostname binding, anchor restriction, or error propagation that the majority enforce. Boringssl-derived code: diff verify-param setup, SNI vs checked-host, and early-return branches against the upstream version Apple ships, on the oldest and newest supported build.
4. **Downgrade surface.** Locate negotiation fallbacks: TLS version fallback retry on handshake failure, cipher-suite/ALPN/group lists built from attacker-influenceable inputs, opportunistic-TLS (STARTTLS-style) upgrade where a stripped upgrade is silently accepted, HTTP/3→TCP and ATS-exception paths, `kSSLSessionOption*`/legacy SecureTransport defaults. The question per fallback: does a client that required the stronger mode accept the weaker one without user-visible failure?
5. **Stale-success evaluation.** Trace async trust evaluation: is the verdict bound to the connection and certificate it was computed for? Look for cached trust results keyed on host only, session-resumption paths that skip re-evaluation after anchor/policy change, and evaluate-then-replace chain swaps (`SecTrustSetPolicies` after evaluate).
6. Record for every candidate: leaf symbol, binary, build, the exact condition under which the decision returns success.

## Gated-vs-ungated differential

Gated path: the client rejects the attacker's certificate (wrong CA, wrong hostname, expired, pin mismatch, downgrade attempt) and fails the connection. Ungated path: the same client, same server name, same attacker proxy, but through the suspect entrypoint (alternate API, fallback retry, resumed session, custom verify block, daemon-specific wrapper) completes the handshake and sends application data. The asymmetry between those two runs is the bug; a lone "accepted" without the rejecting baseline is not evidence.

## Trigger surface / reach

Attacker position is "privileged network position": on-path host, rogue AP/DNS/DHCP/proxy, or malicious intermediate. That is a real boundary only if the client is not already configured to trust the attacker (no installed attacker CA, no user-approved exception, no MDM profile). Reach is the victim's own request: identify an unprompted outbound connection from a system daemon or app (update, config fetch, telemetry, Siri/iCloud endpoints) or one a web/app page can trigger, and confirm by `nettop`/`log stream`/pcap that it actually contacts the attacker-steerable name. Static call-graph reference to a verify function is not reach.

## Gate-0 Verify (mandatory)

The artifact must show a shipping Apple client, in a process distinct from the harness, completing a session against the attacker and exposing observable data. Oracle: attacker TLS proxy transcript plus the victim's own trust-decision log, same run.

Required, all in one bundle:
1. `BASELINE`: same client, same hostname, attacker cert from a CA not in the system store (or wrong-host cert, or downgrade attempt): connection REJECTED, with the client log line / error code. This proves the oracle could say no.
2. `TRIGGER`: the suspect path with identical attacker material: handshake completes (`ssl_handshake_complete`, server-side proxy log of the client's ClientHello + subsequent application bytes).
3. `READBACK`: plaintext the client sent (credential, token, request body, update manifest) captured by the attacker proxy, or client-side acceptance of attacker-chosen content (config/manifest actually applied), proving the effect.
4. Provenance: victim `procName`/path from `log`/`ps`, macOS build, SIP-on, no attacker CA installed (`security dump-trust-settings`, `profiles list` clean), no loopback-only setup that makes the attacker the legitimate peer.

Not artifacts: a harness that disables verification itself; a test client linking boringssl directly (that is a library self-boundary, HOLD per Gate 0); a user clicking "continue" past a certificate warning; a session whose attacker CA the host already trusts.

## Known walls

- Honest tier: usually Tier D at best (logic/MITM with no target flag), and recoverable-DoS or "can't read data" cases are NEG. It rises (C/B) only when the intercepted session carries credentials, tokens or code/config that the client then trusts (update/config injection), proven on the wire. "Privileged network position" advisories (e.g. boringssl CVE-2026-114015 as advised) are patch-diff leads: derive the changed verify path from the build diff and prove it on the pre-fix build; never claim impact beyond the readback.
- Do not re-submit a class already patched; check `appleworm-mem` ledger and the advisory index for the CVE before spending time (patch-sufficiency rule).
- Certificate Transparency, OCSP soft-fail and revocation fail-open are by-design in most Apple clients; a revocation miss is not a bypass unless the client's own policy claims hard-fail.
- ATS exceptions and user/MDM-installed roots are policy, not bugs.
- Wall record for any dead verdict must list: attempted (hostname, chain, pin, downgrade, stale-trust) vs not attempted, build, and why another class cannot live on the surface (`known-walls`).

## appleworm-mem loop

```sh
./bin/appleworm-mem observe -lead tls-mitm-<client>-<build> \
  -surface <binary>:<verify-leaf> \
  -strategy trust-eval-differential \
  -outcome leaked \
  -boundary "on-path attacker -> <victim process> TLS client" \
  -component-class <victim process> \
  -primitive "<verify path returns success without check>" \
  -evidence <mitm-bundle.txt> \
  -note "baseline rejected attacker cert; <path> accepted; plaintext <what> read back; no attacker CA installed"
```

For a bounded client use `-outcome parsed` with the rejecting log line. Typed fields, never only prose.

## Evidence anchors

- Apple advisory 150281/150293: boringssl CVE-2026-114015 ("attacker in a privileged network position may intercept traffic"); diff the boringssl verify path across the fixing build to locate the leaf before hunting siblings.
- Sibling method precedent: `auth-bypass` §16 (stale success return in network handshake) and CVE-2026-84556 (negative-space omission).
