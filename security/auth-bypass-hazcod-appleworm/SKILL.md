---
name: auth-bypass
description: Audit macOS authentication AND authorization boundaries for paths that accept arbitrary credentials, skip credential verification, confuse session state for identity, mishandle crypto-handshake state, or never evaluate an object's access-control list against the caller. Covers local Aqua/session-state auth, keychain ACL / partition-list / securityd ucsp authorization objects, AND network-facing authentication protocols.
---

# macOS authentication-bypass audit

## Invariant

Any operation that is documented to require a specific credential — a keychain password, an authorization right, a biometric/PIN assertion, a SmartCard token credential, a daemon entitlement check, or a network authentication handshake — must actually verify that credential against the protected resource. If a reachable path accepts an arbitrary credential, skips verification when a session factor is present, substitutes session/Aqua state for identity, or confuses a protocol-state success value with an error, the authentication boundary is broken.

Post-authentication is still an authentication boundary when the credential class is weaker than a macOS identity. If a compatibility credential proves only "may view/control this session" (for example a legacy VNC password) and does not bind to a UID/GID, every privileged helper launched after that point must either drop to a defensible least-privilege identity or deny filesystem/security-sensitive operations. Retaining root because no user identity was resolved is a credential-to-authority bug, not a harmless implementation detail.

**Authentication and authorization are different boundaries, and this skill audits both.** Authentication asks "is this credential correct?"; authorization asks "is THIS CALLER entitled to THIS object?". A probe that presents a WRONG credential and gets refused has measured authentication only. It is not evidence about the authorization boundary on the same surface, and it may never be written as `rejected` for the authorization class: with a CORRECT session and no wrong credential anywhere, the caller may still reach an object whose access-control list never named it. Recording a wrong-password refusal as a wall for both classes is a wall record missing clauses (b) "bug classes NOT attempted" and (d) "why a different bug class cannot live on the same surface" from `CLAUDE.md` -> "Required wall record"; the correct verdict for the untested class is a build-bounded HOLD. Measured miss: CVE-2026-84556 (macOS 27, Keychain Access, "An authorization issue was addressed with improved access control") survived five `auth-bypass` passes across 26A5388g / 26A5421a / 26A5425a because every probe drove `SecKeychainUnlock` / `set-key-partition-list` with a wrong password and never touched an ACL.

## Derive-don't-hardcode

On each new macOS build, audit these authentication surfaces and look for the same delegation bug shape. **Trust the shipping binary, not the write-up.** A published advisory may describe one instance of the bug class or claim a related weakness is "independently exploitable"; only a probe run against the exact build can tell you whether that specific variant is still live. Re-derive the handshake from the current daemon binary and treat every build as a fresh audit.

### Local Aqua/session-state auth

1. **Keychain / `userauthd`** — `Security.framework` `SecKeychainUnlock`, `SecKeychainChangePassword`, `SecItemCopyMatching`, `SecKeychainFindGenericPassword`; `userauthd` XPC/Mach endpoints; `SecurityAgent` prompt paths. Look for code that skips password comparison when an "other unlock factor" or session-unlocked state is available.
2. **Authorization Services** — `AuthorizationCreate`, `AuthorizationCopyRights`, `AuthorizationExecuteWithPrivileges`, `security_authtrampoline`. Look for rights (`system.privilege.admin`, `system.privilege.root`) granted based on Aqua session state or external-form blobs that do not encode the original credential.
3. **LocalAuthentication** — `LAContext` evaluatePolicy / evaluateAccessControl. Look for contexts that fall back to session state or allow `LAPolicyDeviceOwnerAuthentication` to succeed without an actual biometric/passcode check.
4. **CryptoTokenKit / SmartCard (`ctkahp`, `CryptoTokenKit`)** — token driver XPC endpoints. Look for authentication state cached per-session rather than per-operation.
5. **Daemon auth helpers** — shared entitlement/authorization helpers that take a label/selector/right-name argument but check a constant entitlement or session state instead (cousin to `xpc-entitlement-audit`; combine both skills).
6. **System Extension / DriverKit / IOKit user-client auth** — `IOServiceOpen` / `IOConnectCallMethod` paths that rely on UID or session state instead of a fresh entitlement/capability check.

### Authorization / access-control objects (is this caller entitled to this object?)

These surfaces are reached with a VALID session and a CORRECT credential. The question is whether the object's own access-control state is enforced against the calling process.

7. **Keychain item ACLs** — `SecAccess` / `SecACL` objects, `SecKeychainItemCopyAccess`, `SecKeychainItemSetAccess`, `SecACLCopyContents` / `SecACLSetContents`, and the per-item trusted-application list. Look for a read/mutate path that consults the keychain unlock state but never evaluates the item's ACL against the caller's code identity.
8. **Partition lists** — `security set-key-partition-list`, the `partition` ACL extension that binds an item to a code-signing team/identity. Look for paths that update or bypass the partition list without re-authorizing the caller, and for items whose partition list is empty or wildcarded.
9. **`securityd` MIG routines** — `ucsp_server_changeAcl`, `ucsp_server_getAcl`, and sibling `ucsp_server_*` routines in `/usr/sbin/securityd`. These take a caller-supplied ACL handle/description; audit whether the routine re-derives the caller's identity from the Mach audit token or trusts a client-supplied identity/handle.
10. **`XPCKeychainSandboxCheck.xpc`** — the sandbox/entitlement check helper on the keychain path. Audit it for the confused-deputy shape: a check performed on behalf of a caller whose identity the helper takes as an argument rather than from the connection's audit token.
11. **Trusted-application lists** — an ACL entry naming a trusted application by path or by designated requirement. Look for matching by path/bundle-id rather than by code-signing requirement, and for a requirement string an unprivileged caller can satisfy.
12. **AuthenticationServices credential store (`ASCredentialIdentityStore`, `AuthenticationServicesAgent`)** — the agent stores, mutates, and DELETES per-app credential identities on behalf of callers. Audit whether a delete/mutate/read re-derives the caller identity from the XPC connection's audit token and evaluates it against the stored identity's owner, or whether a caller-supplied identifier/record is trusted. Measured miss: CVE-2026-86905 (credential delete). The authz-object class is not confined to `Security.framework`; APPLEWORM only ever routed this class to keychain / `securityd` and missed it here.
13. **Non-Security privileged daemons that own per-record ACLs (`cupsd` / CUPS, and any daemon with an owner/policy per object)** — a print queue, job, or subscription carries an owner and a policy (`policy`, `JobPrivateAccess`, `Require user @OWNER`); audit whether cancel/mutate/read re-derives the caller identity or trusts a client-supplied user/owner field. Measured miss: CVE-2026-84540 (CUPS authorization object), the twin of Keychain CVE-2026-84556 on a non-Security daemon. GENERAL RULE for this whole subsection: any daemon that keeps a per-object owner / ACL / allowed-client set and acts on it for an XPC/IPC caller is an authorization-object surface, not just `Security.framework`; enumerate those daemons rather than assuming keychain / `securityd` are the only ones.
14. **Local Network consent (NetworkExtension)** — `NEConfigurationManager` in `/System/Library/Frameworks/NetworkExtension.framework/NetworkExtension` mediates the local-network alert as a mini-TCC consent gate. Audit `-[NEConfigurationManager showLocalNetworkAlertForApp:pid:uuid:query:hasEntitlement:completionQueue:handler:]`, `setPermissionsIfNecessary`, and `setPermissionsIfNecessaryLocked` (added @26A428, the CVE-2026-84585 fix site) for the permission-state confused-deputy / permission-state-race class: mutable cross-principal permission state is observed or raced before it is correctly established under the manager lock. The reachable caller is a sandboxed app with the `com.apple.developer.networking.networkextension` entitlement or a default-application.sb process that can reach `NEConfigurationManager`; the protected object is the per-app local-network permission bit. Measured miss: CVE-2026-84585.
15. **Capability-deputy authorization state** — a daemon that holds a protected-data capability (`com.apple.private.system-keychain`, `keychain-access-groups`, `com.apple.private.tcc.allow`, `com.apple.private.tcc.allow.overridable`, `com.apple.private.security.storage-exempt.heritable`) and is reachable from the default `application.sb` via a `global-name` Mach lookup. Audit whether the daemon's XPC/Mach endpoint re-derives the caller identity from the connection audit token and re-authorizes it against the protected object, or whether it acts on the caller's behalf using its own entitlement. On each build enumerate `application.sb` + `appsandbox-common.sb` `global-name` ∩ capability-entitlement holders and drive the authorization-state probe against every member. Worked members: `devicecheckd` (CVE-2026-84612) and `mediaremoted` (CVE-2026-84628) are confirmed in the same advisory; the remaining `system-keychain` deputies on 26A428 are `AirPlayXPCHelper`, `apsd`, `assistantd`, `bluetoothd`, `managedappsd` (×2 labels), `homed`, `inputanalyticsd`, `mobileassetd`, `nehelper`, `nesessionmanager`, `sharingd`, `callservicesd`.

The common bug shape here is NOT a bad credential. It is an object whose access-control state is either never evaluated, evaluated against an identity the caller supplies, or evaluated against a weaker predicate (path, bundle id, session) than the one the ACL names.

### Network-facing authentication protocols

16. **Screen Sharing / AppleVNCServer / ARD / `screensharingd`** — RFB security-type negotiation and SRP/PAKE handshake. Audit the pre-auth state machine for:
   - Frame-length / message-length validation that returns stale success from a previous read instead of an error.
   - SRP public value `A` not checked modulo `N` (RFC 5054 §2.5.4 requires rejecting `A mod N == 0`; `ccz_cmpi(A, 0)` alone is insufficient).
   - SRP salt `s`, public value `B`, or proof `M1` read without checking length or without propagating read errors.
   - Any security type accepted as "auth complete" before credential verification finishes.
   - ChaCha20-Poly1305 or other session crypto installed only after a verified handshake.
   - Post-auth helper authority after each security type: native Apple authentication should launch file-copy or remote-management helpers as the resolved macOS user; legacy VNC/password-only authentication must not leave `SSFileCopySender`, `SSFileCopyReceiver`, or ARD helpers running with root filesystem authority for attacker-selected paths/bytes.
17. **SSH / IPSec / racoon / VPN daemons** — pre-auth record parsing, length validation, and shared-secret derivation. Look for stale return codes, unchecked `mod N` conditions, and state transitions on error paths.
18. **Wireless pairing / proximity auth** — `rapportd`, IDS, AirDrop, Sidecar, Handoff pairing. Audit PAKE-like or signature-based pairing for zero-key / zero-signature / length-bypass acceptance. Also audit (a) consent state: every pairing entry point (CoreUtils CUPairingSession, CUNANPublisher/CUNANDataSession auto-pairing, CUBluetoothClient, rapportd PairSetup) must block on the user prompt/confirm callback before persisting a pairing; flag any path where auto-pairing mode, a nil prompt handler, or a peer-supplied flag skips it; (b) attempt throttle: _PairingThrottle/_PairingResetThrottle bucket key, reset triggers, and per-session vs global counters; flag a bucket keyed on attacker-chosen identity or reset on reconnect. Run as a negative-space differential across the entry points. Measured misses: CVE-2026-113965 (consent skip), CVE-2026-113964 (throttle bypass). Attempt-counter / rate-limit state bypass (CVE-2026-113969 AirPlay pairing-code limit; same class as 113964): for every short-secret gate (PIN, pairing code, setup code, low-entropy SRP password) locate the counter and check (a) key: is it keyed on an attacker-rotatable identity (peer ID, connection, session UUID, source port)? (b) reset: is it reset on session teardown, failed start, re-advertise/PIN refresh, daemon restart, or a different flow (resume vs setup)? (c) scope: does every sibling entry (setup, verify, resume, PAKE store, BLE vs TCP) increment the same counter? Gate-0 oracle: N+1 wrong attempts accepted past the documented limit from an owned adjacent peer, logged by the victim daemon.
19. **Post-auth compatibility modes** — any network or local service with multiple credential classes (account password, VNC password, guest session, pairing secret, MDM token, recovery/admin token) must map each class to the exact authority it grants before delegating to a helper. Compare helper UID/GID, entitlements, sandbox profile, and allowed operation set across credential classes.

### Pre-auth network auth state-machine checklist (complete before any dead verdict)

For every pre-auth network daemon (`screensharingd`, `AppleVNCServer`, `ARDAgent`, `sshd`, `racoon`, VPN daemons, wireless pairing daemons):

1. **Handshake layout from the binary.** Parse the exact message/frame layout from the current build's disassembly, not from a spec or prior write-up. Record field sizes, endianness, and which read calls feed which state variable.
2. **Length / read-error propagation.** For every field read, identify the error branch. Confirm the branch returns a protocol error and does NOT return the success status of a previous read or a constant zero. `NetBufferRead` returning zero means "I/O succeeded", not "authentication succeeded".
3. **SRP/PAKE public-value validation.** Verify the server rejects `A mod N == 0` (RFC 5054 §2.5.4), not just the literal `A == 0`. A literal `ccz_cmpi(A, 0)` check is insufficient unless a later `cczp_mod_ws` + zero-check is proven to execute on every path.
4. **Salt / public-value / proof length checks.** Verify `s`, `B`, and `M1` lengths are checked before use and that short/long inputs propagate errors.
5. **Security-type / negotiation state.** Verify no security type transitions the state machine to post-auth before credential verification finishes. "No None auth" is not enough — check whether any type installs session crypto or dispatches post-auth handlers prematurely.
6. **Session crypto installation.** Confirm ChaCha20-Poly1305 / AES / other session crypto is installed only after a verified handshake, and that reaching post-auth state without it fails closed.
7. **Live probe.** Build or adapt `scripts/templates/srp-pake-state-machine-probe.py` to send the malformed frames/keys and observe the daemon's response. A static audit alone is a `hold`, not a `dead` verdict.

The common bug shape across all of these: a **reachable path accepts credentials the user did not supply or confuses a protocol success indicator with an earlier successful I/O operation**, while the intended path correctly enforces the credential.

## Gated-vs-ungated differential

- **Intended/gated path**: A GUI prompt, biometric prompt, SmartCard PIN prompt, explicit authorization dialog, or full cryptographic handshake validates the real credential and rejects wrong ones.
- **Vulnerable/ungated path**: A non-interactive API, CLI tool, background process, XPC call, or network connection reaches the same protected resource without that validation because the implementation substitutes Aqua session state, a cached authorization, a default-allow helper, or a stale success return code from a prior read.

## Intra-interface authorization-gate omission differential

The gated-vs-ungated split above compares two *surfaces* reaching one resource. The higher-yield confused-deputy shape lives INSIDE one interface: a daemon exports many selectors on a single XPC/MIG endpoint and gates *most* of them behind an access-specifier / entitlement / audit-token check, but one capability-minting selector omits that check. The bug is negative space — a missing `if`-guard on one leaf among siblings that have it — so a probe that drives the obvious method never sees it, and a `dead`/`hardened` verdict after one gated method is untrusted. You MUST enumerate ALL selectors and diff the gate before any negative verdict on a big-interface deputy.

Procedure (run on every capability-deputy / multi-selector endpoint; do not stop at the first method):
1. **Enumerate the whole interface.** `class-dump` / otool the daemon's exported protocol (e.g. `*XPCInterface`, `*ManagerAccessWrapper`) and list every selector, not just the obviously-named ones.
2. **Identify the deputy's own gate.** Find the access-specifier property / entitlement check / audit-token re-derivation the interface uses to authorize callers (e.g. a `VCAccessSpecifier`-style `allow*Access` boolean, `-validateEntitlementForConnection:`, an `xpc_connection_get_audit_token` re-check). Record which selectors call it.
3. **Compute the omission set.** Any selector that mints or resolves a *capability* — resolves caller-supplied bookmark data into a URL / `*SandboxingURLWrapper`, issues or consumes a `sandbox_extension`, returns a security-scoped resource, hands back a file URL or inode (`fsgetpath` / `fid=`), or vends a token — while NOT calling the gate that >=1 sibling selector calls is a **P0/P1 confused-deputy lead**. The sibling that DOES gate is your proof the check belongs on this path.
4. **Don't trust the integrity blob.** If the caller-supplied identifier carries an HMAC / signature the deputy is supposed to verify, confirm it is actually checked on THIS selector; deputies frequently keep a valid blob while trusting the attacker-chosen provider / domain / item fields around it.

Reach it from a stock App-Sandbox app over the deputy's reachable Mach service; the Gate-0 artifact is the capability (file bytes, sandbox extension, protected state) the same app obtains from the ungated selector but CANNOT obtain from a correctly-gated sibling selector in the same run (`ORACLE_VALID=1`).

This is the authentication/authorization instance of the project-wide **negative-space / omission differential** (`negative-space-differential`): the same enumerate-all-siblings-then-find-the-one-that-omits-the-guard method applies to parser bounds checks, dispatch arms, entitlement checks, and consent gates, not just XPC auth.

## Trigger surface / reach

- **Local attacker foothold**: SSH into the host while the console Aqua session is unlocked (different session, same uid); a background Swift/ObjC app running while the user has an unlocked GUI session; a sandboxed/entitled process that can call a confused auth helper; a LaunchAgent or other uid=501 process that calls an automation API without prompting.
- **Network reach**: any unauthenticated or weakly-authenticated network service that parses a crypto handshake before creating a session (`screensharingd`, `AppleVNCServer`, `sshd`, `racoon`, VPN daemons, wireless pairing daemons). Screen Sharing is off by default; if enabled, the service is pre-auth reachable on the local network.

This class is **both** local authentication-delegation/privilege-confusion AND network-facing protocol-state-machine bugs. Do not restrict it to local Aqua auth.

## Gate-0 Verify

The artifact must prove that a protected operation succeeded with credentials the attacker did not possess. The exact oracle depends on the surface:

- **Keychain**: `scripts/keychain-auth-bypass-probe.m` creates a temp keychain, locks it, unlocks with a wrong password, and reads back a protected item. Expected output: `wrong_pw_accepted=true`, `item_readback=true`, `payload_match=true`.
- **Authorization Services**: A uid=501 process obtains `AuthorizationCreate` rights / executes a privileged tool without supplying the admin password while an Aqua session is unlocked.
- **LocalAuthentication**: A background process calls `-[LAContext evaluatePolicy:localizedReason:reply:]` and receives success without user interaction.
- **CryptoTokenKit / SmartCard**: A caller extracts or uses a token key without PIN entry while a session is unlocked.
- **Screen Sharing / SRP / RFB / VNC**: An unauthenticated network connection reaches a post-auth primitive (e.g., `ServerProcessFileCopyCmd` file read/write, server-init framebuffer, or privileged XPC dispatch) or crashes the daemon with a non-zero FAR in the auth handler. Use `scripts/screensharingd-auth-state-probe.py` as the regression/audit template. On a live target, also capture `ES_EVENT_TYPE_NOTIFY_SCREENSHARING_ATTACH`: a bypassed session shows `session_username: root` and `authentication_type: SRP` (instead of `RSA-SRP`), and `ES_EVENT_TYPE_NOTIFY_EXEC` of `SSFileCopySender` with arguments `0 80` (root / GID 80). The helper carries `kTCCServiceSystemPolicyAllFiles`, so a successful file read/write is a Full-Disk-Access primitive.
- **Screen Sharing / legacy VNC post-auth authority**: a VNC-password-authenticated network peer reaches file-copy operations whose helpers keep root authority. The artifact must include a native-auth baseline where the same file operation runs as the authenticated UID and fails against a protected path, plus a legacy-VNC run where the helper UID/GID and observable effect prove protected-file read or root-owned new-file creation. A service log showing `SSFileCopySender`/`SSFileCopyReceiver` launched as root is supporting evidence; the decisive evidence is protected bytes returned or root-owned state created from remote-controlled input.
- **Keychain / authorization objects (ACL, partition list, `ucsp_server_changeAcl`)**: a uid=501 process with a CORRECT, legitimately-unlocked session reads back or mutates an item whose ACL / partition list does not name it, proven against a same-uid denied baseline for the SAME item (a control item whose ACL is correctly enforced must refuse the same call in the same run). A wrong-password rejection is not this artifact, and `ORACLE_VALID=1` still applies: show the same uid and same API saw the control item ENFORCED before the trigger.
- **AuthenticationServices / CUPS / other per-record-ACL daemons**: a uid=501 process with a correct session deletes/mutates/reads a record (credential identity, print job/queue) whose owner/ACL does not name it, proven against a same-uid denied baseline where a control record with a correctly-enforced owner refuses the same call in the same run. `ORACLE_VALID=1` applies: show the control record ENFORCED before the trigger. The leaked/mutated record carrying a unique attacker-chosen marker, or the deleted victim-owned record, is the observable side effect.
- **Capability-deputy authorization state**: a stock sandboxed app reaches a capability-entitlement holder daemon (`devicecheckd`, `mediaremoted`, or another member of the `application.sb` ∩ capability-entitlement set) over its reachable Mach service and performs a protected operation (System Keychain read/write/delete, TCC-protected state change, privileged credential lookup) that the same app cannot perform against a correctly enforced control object in the same run. `ORACLE_VALID=1` applies: show a same-process, same-sandbox call to a correctly-enforced control path refuses before the trigger succeeds. The leaked/mutated credential, unauthorized state change, or daemon crash with non-zero FAR is the observable side effect.
- **SSH / IPSec / VPN / wireless pairing**: A handshake completes with a zero key, wrong password, or malformed credential and yields a session, shell, privileged operation, or leaked secret.

For every surface the artifact must include:
1. A **baseline** showing the protected operation fails without the credential/session state (denied-baseline).
2. The **attacker input** (wrong password, missing PIN, no biometric, zero SRP key, malformed frame, etc.).
3. The **observable success** (secret readback, privileged tool executed, token operation succeeded, post-auth network primitive reached, crash with non-zero FAR).
4. A note on whether the success occurred from a **distinct session/process/network peer** or only from the same session that unlocked the console.

## Known walls

- Pre-26.4 `SecKeychainUnlock` returning `-128` on a locked keychain is a **build-specific** dead end, not a permanent wall. macOS 26.4 introduced `userauthd` and changed the authentication-delegation path.
- Pre-26.6 `screensharingd` "no None auth" / "session-state only" audit results are **build-bounded and incomplete**. The 26.5.2 Round 3 scan dismissed the daemon with "0 priority hits" based on memory-safety keyword scoring and missed the SRP frame-length error-propagation bug. Any future dead verdict on `screensharingd` must document that auth-state-machine, SRP/PAKE, and RFB security-type bugs were attempted.
- **CVE-2026-43760 is patched in 26.6 and is not an open lead.** Do not re-hunt or package Bynario's Screen Sharing file-copy issue. The lesson to carry forward is the post-auth credential-class differential: a path that authenticates with a non-UID credential must not delegate attacker-selected filesystem operations to a root helper. Any future Screen Sharing/ARD/VNC dead verdict must cover both pre-auth state-machine checks and post-auth helper-authority checks.
- GUI-prompt-only paths that correctly require credentials are not the bypass; the bug is in the non-interactive/automation path.
- `AuthorizationCreate` returning `errAuthorizationSuccess` for an empty authorization is often by-design for empty rights; the bug requires obtaining a **protected** right without the credential.
- `LAContext` success inside the same process that just authenticated is expected caching; the bug requires a **different** process/session to succeed without fresh user interaction.
- Headless/SIP-off runtime hosts with no Aqua session cannot validate session-state-dependent auth bypasses. The probe may report `has_aqua_session=true` on a headless console session; that only means a console session dictionary exists, not that an unlocked GUI is present. The real artifact requires a SIP-on GUI host/VM with an unlocked Aqua session and a probe run from a distinct session or background process. Network-auth bypasses that do not require Aqua (e.g., `screensharingd` pre-auth SRP) can be validated on a headless/SIP-off host if Screen Sharing can be enabled programmatically (e.g., via `kickstart`).

## The appleworm-mem loop

Record a confirmed finding (keychain example):

```bash
./bin/appleworm-mem observe -lead auth-bypass-keychain-<build> \
  -surface Security.framework:userauthd \
  -strategy auth-logic-diff \
  -outcome leaked \
  -evidence <probe-log.txt> \
  -note "SecKeychainUnlock accepted wrong password on <build> with Aqua session unlocked; readback of protected item succeeded"
```

Record a network-auth finding:

```bash
./bin/appleworm-mem observe -lead auth-bypass-screensharingd-srp-<build> \
  -surface screensharingd \
  -strategy auth-state-machine-audit \
  -outcome leaked \
  -evidence <probe-log.txt> \
  -note "screensharingd accepted SRP A=N (mod N == 0) / oversized frame on <build>; reached ServerProcessFileCopyCmd / post-auth RFB loop"
```

Record a post-auth credential-to-authority finding:

```bash
./bin/appleworm-mem observe -lead auth-bypass-screensharingd-vnc-helper-authority-<build> \
  -surface screensharingd \
  -strategy post-auth-credential-authority-differential \
  -outcome leaked \
  -evidence <probe-log.txt> \
  -note "legacy VNC credential has no UID binding; file-copy helper kept root authority and returned protected bytes / created root-owned state while native-auth baseline denied"
```

Record the reusable heuristic:

```bash
./bin/appleworm-mem learn -surface screensharingd \
  -claim "Pre-auth network auth handlers (SRP/RFB/VNC/SSH/IPSec) can return stale success from a prior read or accept zero/mod-N public values; audit error propagation and mod-N checks on every build" \
  -validated
```

On a headless host that cannot provide an Aqua session, record the blocker:

```bash
./bin/appleworm-mem observe -lead auth-bypass-<surface>-<build> \
  -surface Security.framework:userauthd \
  -strategy auth-logic-diff \
  -outcome hold \
  -note "AQUA_SESSION_REQUIRED: headless runtime cannot test session-state auth bypass; needs SIP-on GUI host/VM verification"
```

## Evidence anchor

- **CVE-2026-43728**, macOS 26.4–26.5.2 (builds 25E2xx–25F84). The keychain instance of this class is documented by Apple in the `security` man page note added in 26.4: "Unlocking the login keychain might succeed when an incorrect password is presented, if other unlock factors are available." Public write-up: [The Keychain CVE Where Every Key Fits](https://boberito.medium.com/the-keychain-cve-where-every-key-fits-055f377618be).
- **Screen Sharing SRP frame-length bypass**, macOS ≤ 26.5, fixed in macOS 26.6. Pre-authentication `screensharingd` accepted an oversized SRP frame because the "frame too large" error branch returned the stale success status from the preceding 4-byte read. The connection then entered the post-auth RFB loop, exposing root file read/write via the file-copy protocol. The same code path also failed to reject SRP public value `A ≡ 0 (mod N)`, allowing password bypass by sending `A = N`.
- **CVE-2026-43760**, Screen Sharing Server, fixed in macOS Tahoe 26.6 / Sonoma 14.8.8. Bynario reported that after legitimate legacy VNC-password authentication, `screensharingd` file-copy helpers kept root authority for remote-selected paths/bytes, producing protected-file read and root-owned new-file creation. Apple described the advisory impact as sensitive-data access; the public write-up demonstrates the stronger authority-confusion consequence.

- **CVE-2026-84556**, macOS 27, Keychain Access. Apple's verbatim impact/fix: "An authorization issue was addressed with improved access control." This is the authorization half of the class and the reason the surfaces above exist: APPLEWORM ran this lane against this exact component five times (`data/learning/outcomes.jsonl` lines 5919, 7915, 11231, 11893, 12191) and wrote `rejected` four times, every probe driving an unlock with a WRONG PASSWORD. One of those notes even names the untested entry point ("Coverage is upstream unlock gate only, not `ucsp_server_changeAcl`") and still recorded a negative verdict. The lane could not have found this class: a term census over the whole `skills/` tree returned zero hits for `SecACL`, `SecAccess`, `SecKeychainItemCopyAccess`, `ucsp`, `changeAcl`, `partition`, and `trusted application`.

- **hotd0g `siriactionsd` / VoiceShortcuts sandbox escape**, iOS/macOS, reported 2026-07-24 and dropped as a public 0-day in 2026-12 (unfixed at drop). `siriactionsd` vends `com.apple.siri.VoiceShortcuts.xpc` (`VCVoiceShortcutManagerXPCInterface`, ~70 selectors). `-[VCVoiceShortcutManagerAccessWrapper resolveBookmarkData:completion:]` resolves caller-supplied bookmark data into an `FPSandboxingURLWrapper` sandbox extension WITHOUT the `VCAccessSpecifier.allowFileBookmarksAccess` gate that its sibling `-resolveFilePath:workflowID:completion:` enforces, and never re-checks the identifier's HMAC provider/domain/item fields. Chained with a `PhotosFileProvider` / `LocalStorage` path-traversal (`item=../../../../Data/Application`, `fid=<inode>` via `fsgetpath`) for cross-container read/write. APPLEWORM's capability-deputy census enumerated this exact deputy (reachable over `com.apple.siri.VoiceShortcuts.xpc`) and the lane hunted an *adjacent* selector (a WorkflowKit smart-prompt consent angle) but never ran the intra-interface gate-omission differential across all selectors — the same miss shape as CVE-2026-84556. This is why the differential section above is mandatory, not optional.

This skill treats both CVEs as instances of the broader auth-delegation / auth-state-machine class; future cycles hunt the same shape in Authorization Services, LocalAuthentication, CryptoTokenKit, daemon auth helpers, and network-facing authentication protocols.
