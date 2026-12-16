---
name: sandbox-tcc-bypass
description: >
  Hunt App-Sandbox and App-Store-class paths where a system API or daemon returns TCC- or
  privacy-protected data without enforcing the caller's per-app permission. Require populated,
  non-attacker-supplied data plus a same-process denied front-door baseline as the Gate-0 artifact;
  reject public-capability, empty-result, loopback, and custom-profile false positives. Use for
  Spotlight/MDQuery, SystemConfiguration, FSEvents, recent-items, recentsd, nehelper, and sibling
  privacy side channels. This is a logic/privacy class, not a memory-corruption workflow.
---

# sandbox-tcc-bypass

## 1. Invariant (one line)

**A sandboxed process asks a system API for data; the API hands back TCC/privacy-protected data without a permission prompt, because the daemon that serves it does not re-check the caller's TCC on that path. Capture the protected data, then prove the direct TCC-gated API denies the same process.**

The bug is never "the data is sensitive" — it is "the data is reachable through a side channel that forgot to enforce TCC, while the front-door API (Contacts.framework, CoreLocation, EventKit, direct file read) correctly prompts/denies."

This is a pure LOGIC/PRIVACY class. The §9/§9d memory-safety machinery does not apply. What applies: §10 public-capability differential (prove the same uid/sandbox cannot already get it the documented way) and reached-but-aborted (the data must come back POPULATED and real, not empty/zeroed).

Apple's TCC Target Flag is only for modifying the user or system TCC database (`integrity_flag` + `tccutil flag check`). Most sandbox privacy side-channel reads do not modify TCC.db, so mark `target_flag=not_applicable` and keep the proof as returned protected data + denied front-door baseline. If a lead actually mutates TCC.db, switch to `apple-target-flags` and capture `User: modified` or `System: modified`.

## 2. WHERE it recurs — deriving the side channels

Do not hardcode the known instances. Derive candidates: enumerate the system frameworks/daemons a sandboxed app can reach (mach-lookup allowed by the default App-Sandbox profile) that return data DERIVED from TCC-protected stores, and check whether the path re-checks TCC.

- **Spotlight / MDQuery / MDItem (mds, mdworker)**: the metadata index is built by privileged importers over the WHOLE home dir, then queried by anyone. Any kMDItem* attribute that mirrors protected data is a candidate: `kMDItemLatitude`/`kMDItemLongitude` (Photos EXIF GPS), `kMDItemWhereFroms` (download provenance URLs), `kMDItemUsedDates`/`kMDItemLastUsedDate` (file-access timeline), contact/calendar items via `kMDQueryScopeHome`. `MDQueryCreate` + `MDQuerySetSearchScope(kMDQueryScopeHome)` from inside the sandbox often returns rows the app could never read by opening the files. `MDItemCreate` on a specific path is usually blocked — the QUERY path is the gap.
- **SystemConfiguration (configd / SCDynamicStore)**: cached network state mirrors location-sensitive data. `SCDynamicStoreCopyValue` on Wi-Fi keys / `CachedScanRecord` returns current SSID/BSSID = a geolocation oracle, with no Location TCC.
- **FSEvents (fseventsd)**: an FSEventStream over `/` or the real home path streams file-create/modify events for the whole user — AddressBook, CloudDocs, Knowledge — even though the sandbox container is supposed to scope the app. Historical replay (`kFSEventStreamEventIdSinceNow` backwards) leaks a file-activity history.
- **LaunchServices (coreservicesd / LSSharedFileList)**: recent documents/apps/servers across all apps.
- **recentsd / sharing daemons**: `executeSearch:` style queries that resolve Contacts/handles daemon-side.
- **nehelper (com.apple.nehelper)**: globally sandbox-allowed `mach-lookup`. CacheManager delegate command1 with NO uid field returns the whole cross-context VPN/network-config cache to an unentitled uid=501 caller: every VPN config UUID, `match-domains` (e.g. a real Tailscale `*.ts.net.` domain), `included-routes`/`subnet-addresses`. PROVEN 25F84 — the leaked domains/routes are another context's config the caller could not supply. This is a DISTINCT, un-walled leak from the RelayManager delegate-class-id=14 keychain path (that one is patched-public $0, gated behind a signed `com.apple.relay.managed` config); do not fold this CacheManager leak into that wall. Sibling nehelper delegate commands that echo cached config without an audit-token/uid check are the next variants. The 14-delegate sweep found only ONE other class unentitled-reachable besides CacheManager (class-id 1): class-id 10 NEHelperWiFiInfoManager, whose init also gates on **NONE** — but unlike command1, its Wi-Fi readback (SSID/BSSID -> geolocation oracle, same class as the SCDynamicStore CachedScanRecord leak above) has a DOWNSTREAM consumer gate (`com.apple.captive.private` OR `com.apple.developer.networking.wifi-info` OR CLLocationManager auth). So do NOT assume it is un-walled like CacheManager; the EV is in finding a WiFiInfoManager command whose result path skips that consumer check, or another class-id 1 command with the same no-uid shape as the proven command1. Enumerate each class-id's per-command uid/audit-token check from the dispatch table before calling a command reachable; `connectionHasEntitlement:name:` is a pure presence check that does not validate the value.

DERIVATION DISCRIMINATOR: the leak exists when the data is served by a DAEMON that indexed/cached it with privilege and answers a generic query, NOT when the app must open the protected file itself. Front-door frameworks (Contacts, EventKit, CoreLocation, Photos) enforce TCC; their SIDE-CHANNEL mirrors (Spotlight attribute, configd cache, FSEvents stream, LS list) are where the gate is missing.

## 2b. The flag-eligible twin — TCC.db MODIFICATION (the `tcc` Target Flag)

The read side channels above are `target_flag=not_applicable`. The HIGHER-value twin is a primitive that MODIFIES the user or system TCC database — granting a permission the caller was never granted, inserting/updating an `access` row, or flipping `auth_value`. That primitive IS Apple's `tcc` Target Flag, and a bypass you can convert into a silent self-grant of Camera/Mic/FDA/ScreenCapture is a materially stronger, flag-backed finding. Hunt it DELIBERATELY (under `prefer-memory` the fleet still rotates here) — do not wait to stumble into it.

WHERE it recurs (derive, don't hardcode):
- **tccd clients with no caller authz** — XPC/Mach services that ask tccd to set/reset a permission for a target bundle-id while trusting a spoofable caller (PID / audit-token / bundle-id) instead of the user-consent UI or a private entitlement. Flag `TCCAccessSet`-style sinks reached without the consent prompt.
- **Confused-deputy writers of the TCC.db file** — a daemon (root, or holding the data-vault / `kTCCServiceSystemPolicyAllFiles` entitlement) that opens and writes `~/Library/Application Support/com.apple.TCC/TCC.db` (user) or `/Library/Application Support/com.apple.TCC/TCC.db` (system) from an attacker-supplied path / bundle-id / row — symlink swap, migration/restore, profile-install paths.
- **Profile / MDM sinks** (`misagent`, `mdmclient`, ConfigurationProfiles) that turn an attacker-influenceable payload into a TCC grant without the supervision/consent gate.
- **migration / cloning helpers** that copy or merge TCC rows across containers or users.

BOUNDARY: an unentitled process the attacker controls, with NO ability to grant itself the permission through the normal consent UI. The win is a row in TCC.db the caller could not otherwise create.

FLAG CAPTURE (the Gate-0 artifact — load `apple-target-flags`):
1. `tccutil flag reset` (baseline the integrity flag).
2. run the real PoC that drives the write primitive.
3. `tccutil flag check` → capture `User: modified` / `System: modified` → `FLAG_CAPTURED=tcc:user|system`.
Plus the §10 differential: show the same caller CANNOT set that row via any public path (the consent UI never appeared; `tccutil` as the same uid is denied), and re-read the new row from TCC.db OUT-OF-PROCESS to prove it persisted. A dispatched-but-rolled-back write is NOT a flag — `tccutil flag check` must report modified AND the row must be present on re-read. (Per apple-submission-report: a captured tcc flag goes IN the report; a not-captured attempt does not — keep that verdict internal.)

## 3. The reach / controlling boundary

State the trust frame concretely: an **App-Store-class sandboxed app** (entitlement `com.apple.security.app-sandbox = true`, no Contacts/Location/Photos/FDA capability) is the attacker. It does a `mach-lookup` the default sandbox profile allows (to mds, configd, coreservicesd, fseventsd) and issues the query. The user installed a normal-looking app; it silently harvests protected data with no prompt. Prove the sandbox is ACTIVE — run as a real signed sandboxed app, or under `sandbox-exec` with an App-Sandbox-equivalent profile (CLAUDE.md Xcode-project preference: Apple strongly prefers an Xcode App-Sandbox target for these).

Static reach is not reach (§11): actually issue the call from inside the sandbox and capture the bytes.

## 3b. Cheap filter BEFORE spawning an Apple helper as the deputy

Several side channels in §2/§2b are shaped as *confused deputy*: an unprivileged caller starts an Apple-signed helper (an `.xpc`/`.bundle` support binary, a daemon's `Contents/Support/` tool) and reads the protected data the helper opens with its own privilege. On a SIP-on/AMFI-on target that helper is frequently **parent launch-constrained** and is `SIGKILL`ed before `main`, so the entire shaping is dead and no harness can rescue it. Run the filter before building anything:

```sh
codesign -dvvv <helper-binary> 2>&1 | grep -A2 "Launch Constraints"
```

- `Has Parent Launch Constraints` (or self/responsible constraints) ⇒ direct spawn is dead on every SIP-on target. Decode the allowed parents from the code-signature blobs (`0xfade8181` self, `0xfade8182` parent, `0xfade8183` responsible — there is no `codesign --launch-constraints` flag) and decide whether any reachable shaping remains with an allowed parent. Otherwise record the wall and pivot; do not build the harness.
- No launch-constraint line ⇒ the shaping is live, proceed to §4.

Recognise the kill so it is never filed as a crash, a TCC denial, or transient-infra:

```
exception   = EXC_CRASH, signal "SIGKILL (Code Signature Invalid)"
termination = {"namespace":"CODESIGNING","code":4,"indicator":"Launch Constraint Violation"}
```

**A bare-host success that predates this filter is a SIP-off artifact.** Launch constraints are NOT enforced with SIP disabled, so a prior "runtime confirmed" capture from a SIP-off host proves nothing about the boundary (CLAUDE.md TL;DR #2) — re-run on the SIP-on base before believing it. Evidence anchor: `com.apple.SSFileCopySender` on 27.0/26A5421a, parent-constrained to the screen-sharing daemon/agent family, `DEPUTY_STATUS=0x9` and `DEPUTY_BYTES=0` on every path including a world-readable `/tmp` control file; the earlier uid=501 Desktop-secret capture came from a SIP-disabled host. See `harness-build` for the same filter in the general harness contract.

**Guest-seat trap for verify-vm runs.** `tart exec` seats guest commands as `root` with `HOME=/var/root`, so a lane that stages victims in `$HOME/Desktop` / `$HOME/Documents`, or that relies on a `getuid() != 0` admission path, exercises neither and reports a false negative. Drop to a non-root uid in the guest and stage the victims in that user's real home before calling the channel walled.

## 4. DIFFERENTIAL — the side channel returns it, the front door denies it

This is the heart of the proof. In ONE run, from the SAME sandboxed process:
1. Call the side channel → capture the protected data POPULATED (real contact names, real lat/long, real BSSID, real download URLs).
2. Call the documented TCC-gated front door for the same data → show it is DENIED or prompts (CNContactStore authorization = denied; CLLocationManager = denied/undetermined; open the EXIF file directly = EPERM; EventKit = denied).
The side-channel-succeeds / front-door-denies pair, captured together, IS the artifact and the §10 differential at once.

## 5. VERIFY — capture the observable effect (Gate-0)

There is no crash here. The runtime proof is the captured protected data + the denied baseline.
- Print `target_flag=not_applicable` for read-only side channels, with reason "does not modify TCC database"; do not claim Apple's TCC Target Flag unless `tccutil flag check` reports modified after the real PoC.
- Print the actual leaked values (≥ a few real rows: "Jane Doe <jane@…>", "37.7749,-122.4194", "BSSID a4:..", "https://evil.example/x.dmg"). Concrete bytes, not a count alone.
- Show the front-door denial in the same log (authorizationStatus == denied/restricted, or EPERM).
- Cross-check the leaked data is REAL (matches something on the box: a known contact, the actual current SSID via `networksetup -getairportnetwork`, a real downloaded file's true origin), so it is not an empty/zeroed no-op.
- Write the captured evidence to the app container so the analyst can `cat` it.
- Record: `${MEM} observe -surface sideeffect:tcc -strategy <chan> -outcome leaked -novel -note "<what leaked + baseline denied>"`. `leaked` is a first-class Gate-0 artifact (scored like a crash). Confirmed novel ones auto-route to the central findings sink + Slack.

### reached-but-aborted is NOT a leak
A query that DISPATCHES but returns empty/zeroed rows because the sandbox cannot supply the needed scope is NEG (cf. the cdpd state-oracle that returned uniform zeros). The rows must come back POPULATED with real protected data. An empty MDQuery result set is not a bypass.

### attacker-loopback is NOT a leak
Data the app itself wrote/owns is not protected data. The leaked bytes must originate from OTHER apps / the user's protected stores, provably outside the app's own container.

## 6. Impact / tier

- Contacts / Calendar / Photos-GPS / Location(SSID→geo) read from App Sandbox with no prompt: **Tier-B** (TCC bypass of a privacy-protected class).
- Download provenance (kMDItemWhereFroms), file-access timeline (kMDItemUsedDates), recent-items: **Tier-C/D** (significant privacy data, weaker than Cam/Mic/FDA).
- Lead the report with the concrete capability ("any App Store app silently reads the user's Contacts / home address / browsing-download history, no prompt"), no hedging.

## 7. KNOWN WALLS (verified — do not re-walk)

- **MDItemCreate(path) is usually blocked; the MDQuery path is the gap.** Don't conclude "Spotlight is gated" from the per-item API failing — test the query API.
- **Empty result set = reached-but-aborted = NEG.** Many scopes return nothing inside the sandbox; only a POPULATED result is a finding.
- **Biome / ~/Library/Biome is TCC-blocked at the filesystem level** (isDataAccessible=YES is misleading; BiomeAgent AMFI-gates the access entitlement). Dead — do not re-investigate.
- **Knowledge / Apple Intelligence context XPC is gated** — dead.
- **db empty on a fresh box ≠ no bug.** recentsd/Messages/FaceTime side channels read empty on a machine with no history; verify on a host with real user data before calling it dead, but never SUBMIT an empty capture.
- **Headless display-bound effects are out of class here** — this class is about RETURNED DATA, not Camera/Mic CAPTURE (which needs a GUI/display to prove). If the only "proof" needs a screen/camera, it belongs to a different (display-bound, headless-dead) class.

## End-of-finding loop

After each result (data captured + baseline denied, or wall hit), append one line to memory via `${MEM} learn -surface sideeffect:tcc -claim "<channel>: leaked <data> from sandbox; front-door <api> denied; tier=<T|NEG>" [-validated -reward 5]` (validated ONLY with a captured runtime artifact). One entry per result as it lands. Re-derive the next side channel (Section 2); do not stop to ask where next.
