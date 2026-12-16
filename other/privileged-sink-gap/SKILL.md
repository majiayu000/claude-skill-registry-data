---
name: privileged-sink-gap
description: >
  Hunt the LOGIC class where an attacker-controlled field reaches a privileged sink (URL open / LaunchServices dispatch, PDF/font/image parser, hasEntitlement check) on a path that LACKS the gate a hardened sibling path has. Same security decision (show-alert? allow-scheme? parse-under-Lockdown? has-entitlement?) is made WITH the gate on the main/blessed path and WITHOUT it on a sibling (XPC helper, alternate scheme handler, nil-fallthrough, default-YES, alternate auth_data field). The observable side-effect (the outbound request, the dispatched URI, the returned escrow record, the parsed-under-Lockdown render) IS the Gate-0 artifact. Grounded in: CalendarUI EKUIVirtualConference nil-fallthrough, DiskImages2 AEA URL injection, Lockdown-Mode CGPDFService entitlement gap, cdpd hasEntitlement defaults-YES, rapportd setupBrowseHandlers missing checkPid:hasEntitlement:.
---

# privileged-sink-gap

## 1. Invariant (one line)

**An attacker-controlled field flows into a privileged sink; the security gate that should fence the sink is enforced on one code path and ABSENT on a sibling path. Find the ungated sibling, drive the attacker field through it, capture the side-effect.**

The sink does something the caller is not normally allowed to do: dispatch a URI via LaunchServices, beacon to an attacker host, parse attacker bytes under Lockdown Mode, hand back an iCloud escrow record. The gate is the decision that is supposed to stop it: an allowed-scheme check, a confirmation alert, a Lockdown disable-parser entitlement, a `hasEntitlement` test, a HMAC over the input. The bug is never "the sink is dangerous" — it is "the sink is reachable through a path that forgot the gate, while the obvious path remembers it."

This is a pure LOGIC class. No memory corruption. The whole §9/§9d/§9e caller-trace machinery does not apply. What applies instead: §10 public-capability differential (prove the same uid cannot already get the effect), and the reached-but-aborted rule (the sink must produce the observable mutation/effect, not just get called).

## 2. WHERE it recurs — deriving the candidate sinks and their ungated siblings

Do not hardcode the five known instances. Derive candidates. The recurring shapes, each with the real finding that proves it:

### Shape A — nil / default fallthrough in an alert/allow decision
A method that returns "is this dangerous, do I need to warn / block?" has a branch where a missing object falls through to the permissive answer. CalendarUI `-[EKUIVirtualConference needsToPresentConfirmationAlert]` (26.4.1 @ `0x1a6290454`): `ldr x0,[x0,#0x8]` loads `self->_conference`; `cbz x0` to the nil branch; the nil branch does `mov w19,#0x0` — returns NO unconditionally, skipping URL-scheme validation entirely. When `_conference` is nil but `_url` is set (a `.ics` CONFERENCE field with no parsed conference object), the URL dispatches via LaunchServices with no alert.

Derive these by: dumping every selector named `needsTo*`, `should*Alert`, `shouldWarn*`, `isAllowed*`, `requires*Confirmation`, `can*` on UI/dispatch frameworks; decompiling each; looking for a `cbz`/`cbnz` on an object pointer that jumps to a branch returning the SAFE-LOOKING-BUT-PERMISSIVE constant (0 for "no alert needed", 1 for "allowed"). The fix sibling is the next OS version: diff N vs N+1, the patched method adds the check the nil branch skipped (26.5 @ `0x1a6367454` added `conferenceURLHasAllowedScheme:` on exactly the `_url`-set path).

### Shape B — alternate input channel / alternate field for the same sink
Two fields (or two ABI channels) feed the same sink; one is validated/authenticated, the sibling is not. DiskImages2 AEA: `+[DIKeyRetriever WKMSKeyWithURL:authData:destKey:destKeySize:error:]` (26.4.1 @ `0x23fce0030`) reads the key-fetch URL straight from the `.dmg.aea` auth_data field `com.apple.wkms.fcs-key-url` via `_get_auth_data_value` with no host validation, then `+[DIKeyRetriever getRequestWithURL:error:]` (@ `0x23fcdf990`) dispatches it via `[NSURLSession sharedSession]` — no DAW token, no entitlement. 26.5 renamed the field to `com.apple.wkms.url` and added `+[DIKeyRetriever WKMSShippingKeyWithURL:metadata:error:]` (@ `0x240631174`) but STILL applied no host validation: the sibling field survived the rename. The KKMS sibling (`com.apple.knox.url`, `+[DIKeyRetriever KKMSKeyWithURL:destKey:destKeySize:error:]` @ `0x240630f7c`) is gated only by an Apple-internal `/usr/local/bin/appleconnect` DAW-token spawn that fails on stock Macs.

Derive these by: for any sink that consumes a string/URL/path from a structured input (plist, AEA auth_data, XPC dict, archive prologue), enumerate ALL keys/fields that can land in that sink. Grep the framework for `objectForKey:`, `_get_auth_data_value`, `AEAAuthDataGetEntry`, `valueForKey:` calls whose result reaches the sink. One field is the blessed one with validation; look for the sibling field that reaches the same sink without it.

### Shape C — XPC helper lacks an entitlement the main path carries
A security policy is enforced by a process-startup entitlement. The main app holds it; the out-of-process helper that does the same parsing does not, so the policy silently does not apply in the helper. Lockdown Mode: CoreGraphics gates PDF parsing on a byte at `[0x1e99f4000 + 0x150]` (fonts `[+0x152]`), set by the `com.apple.coregraphics.disablepdf` / `com.apple.coregraphics.disableinmemoryfonts` entitlement (or `_CGEnterLockdownModeForPDF`). `_CGPDFDocumentCreateWithProvider` / `_CGFontCreateWithDataProvider` return NULL when the flag is set. Only ~6 BlastDoor services carry the entitlement. QuickLook (`quicklookd`, `QuickLookUIService.xpc`, `QuickLookSatellite.xpc`, `PDF.qlgenerator`), Spotlight (`PDF.mdimporter`, `mdworker_shared`), and the actual `CGPDFService.xpc` parser do NOT — so they parse attacker PDFs/fonts even with Lockdown Mode ON.

Derive these by: identify the entitlement that implements a security mode (Lockdown disable-parser flags, hardened-runtime flags, restricted-decoding flags). Enumerate every Apple binary/XPC service that processes the same attacker-reachable data type (`codesign -d --entitlements - <bin>` across `/System/Library/.../XPCServices/*.xpc`, `*.qlgenerator`, `*.mdimporter`, `*.appex`). The set that touches the data MINUS the set that holds the entitlement = the ungated siblings.

### Shape D — `hasEntitlement` defaults to YES when the entitlement is absent
A daemon's per-connection entitlement check returns YES (allow) for a missing entitlement instead of NO (deny). cdpd `_connection:hasEntitlement:` defaults-YES (disasm confirmed): a sandboxed caller with NONE of the relevant entitlements gets an allow-mask of `0x9B` (bits 0,1,3,4,7 auto-yes). Bit 3 (`_allowDataRecovery`) auto-yes lets `fetchEscrowRecordDevicesWithContext:` return 6 real CDPDevice escrow records whose SHA-256 recordIDs cross-check exactly against the Octagon trusted-peer hashes in `otctl status`. (Contrast bits 2/5/6 which are REAL-checked and return `err=-5302` to an unentitled caller — those are the correctly-gated siblings inside the same daemon.)

Derive these by: decompile every daemon `*:hasEntitlement:` / `*entitlement*` / `shouldAcceptNewConnection:` helper. Look for the default/else branch when the entitlement string is not found: does it `mov w0,#1` (allow) or `mov w0,#0` (deny)? Default-allow on a missing entitlement is the bug. Map which selectors gate on which bit, then split into auto-yes (reachable) vs real-checked (blocked) — only the auto-yes set is the finding.

### Shape E — missing PID/entitlement check on a request handler, present on a sibling handler or in N+1
A request-handler block sets up a privileged action (network agent, AWDL browse, policy session) without checking the caller's entitlement, while a sibling handler — or the same handler in the next OS version — does check. rapportd `-[RPNWNetworkAgent setupBrowseHandlers]_block_invoke` (26.4.1 @ `0x10007a0c0`): reads the caller pid via `_nw_parameters_get_pid` then falls straight through to NEPolicySession + AWDL browser activation with NO `checkPid:hasEntitlement:` call. 26.5 (@ `0x10007a700`) inserted `+[RPNWUtils checkPid:hasEntitlement:]` against `com.apple.private.application-service-browse` and `tbz w0,#0,...` to ignore unentitled callers. The unfixed siblings (`findListenerForAgentClient:`, `updateClientBrowseResult:`, `_clientBonjourAWDLBrowserEnsureStarted`) gained no gate.

Derive these by: diff a daemon N↔N+1; any newly-inserted `checkPid:hasEntitlement:` / `checkEntitlement:` / `xpc_connection_get_audit_token` + entitlement-lookup is a confession that the N path was ungated. Then enumerate sibling handlers in the SAME daemon that reach the same privileged action and confirm they did NOT also get the gate.

### Shape F — helper keeps privileged identity on a weaker credential path
A service has two authenticated paths into the same privileged sink. The native/account path resolves a macOS user and launches the helper under that UID; a legacy/compatibility credential path proves only limited session control and resolves no UID, so the helper silently keeps root. Screen Sharing CVE-2026-43760 is the evidence anchor: native Screen Sharing authentication launched file-copy helpers as the authenticated user, while legacy VNC-password authentication left `SSFileCopySender` / `SSFileCopyReceiver` with root filesystem authority for remote-selected source paths, destination directories, filenames, modes, and bytes.

Derive these by: enumerate daemons that delegate attacker-controlled operations to helper tools after authentication (`screensharingd`/ARD, Remote Management, file transfer, backup/restore, device management, sharing services). For each credential class, trace the same operation through helper launch and record UID, GID, entitlements, sandbox, allowed path root, and operation set. A mismatch is only a bug when the weaker credential reaches a privileged sink the native user path cannot reach.

## 3. The controlling field

Across all shapes, name the exact attacker-controlled field and prove the attacker sets it from outside the trust boundary:

- CalendarUI: the CONFERENCE / `URL` value inside a `.ics` file the victim is invited with. Attacker authors the `.ics`. 19 of 22 schemes dispatch (`javascript:`, `smb:`, `vnc:`, `file:`, custom).
- DiskImages2: the URL string inside the `.dmg.aea` auth_data (`com.apple.wkms.fcs-key-url` / `com.apple.wkms.url`). Attacker authors the archive.
- Lockdown: the PDF/font bytes inside an attachment/file the victim receives (iMessage, Mail, AirDrop, anything QuickLook or Spotlight touches). Attacker authors the document.
- cdpd: the CDPContext supplied over XPC by a sandboxed app — except note the escrow path resolves the account daemon-side, which is WHY it works without an attacker-supplied altDSID (see Wall below).
- rapportd: the `nw_agent_client` / browse-descriptor parameters supplied by any local process with nw_agent reach.
- Screen Sharing file-copy authority: the RFB/VNC file-copy source path, destination directory, filename, mode, and file bytes supplied by the remote viewer after authentication. The gate is not "can the protocol copy files"; the gate is "which UID/GID is allowed to perform this copy."

If you cannot point at the byte/field the attacker sets and the boundary they set it across, you do not have this bug.

## 4. DIFFERENTIAL — the gate vs its absence

This is the heart of the skill: show the gate exists on one path and is missing on the sibling, side by side, from disassembly. The N↔N+1 diff is the cheapest way to find the gate's NAME.

| Finding | The gate (present) | The ungated sibling (absent) |
|---|---|---|
| CalendarUI | 26.5 `conferenceURLHasAllowedScheme:` on the `_url`-set path | 26.4.1 nil-`_conference` branch returns NO (no alert), skips scheme check |
| DiskImages2 | (none even in 26.5 — no host validation on either field) | both `com.apple.wkms.fcs-key-url` and renamed `com.apple.wkms.url` reach `getRequestWithURL:` unvalidated |
| Lockdown | `com.apple.coregraphics.disablepdf` entitlement → CG flag set → parser returns NULL | QuickLook / Spotlight / CGPDFService.xpc lack the entitlement → flag never set → parser runs |
| cdpd | bits 2/5/6 real-checked → `err=-5302` to unentitled caller | `_connection:hasEntitlement:` default-YES → bits 0,1,3,4,7 → escrow records returned |
| rapportd | 26.5 `checkPid:hasEntitlement:` for `com.apple.private.application-service-browse` | 26.4.1 block falls through to AWDL activation with no pid check; 26.5 siblings still ungated |

Two ways to source the gate's name:
1. **Version diff** (best). Pull the framework/daemon at N and N+1, decompile the candidate method in both. If N+1 adds a check that N lacks on the attacker-reachable branch, that added check IS the gate and its absence in N is the bug. This is exactly how `conferenceURLHasAllowedScheme:` and rapportd's `checkPid:hasEntitlement:` were found.
2. **Sibling diff within one version**. When the same version has a gated path and an ungated path (Lockdown: BlastDoor-vs-QuickLook; cdpd: bit-5-vs-bit-3; DiskImages2: WKMS-host-pinning-strings-vs-KKMS-any-URL), the gated path tells you what the ungated path is missing.

Quote BOTH sides in the report. The gate's presence elsewhere is the proof it was supposed to be there.

## 5. Reach

State the concrete victim action and the trust frame, no hand-waving:

- **1-click `.ics`**: victim opens / accepts a calendar invite. Click "Join" dispatches the URI. Trust frame: clicking a UI "Join" button is not the same as typing `open <url>` in a shell (relevant to §10 below).
- **1-click `.dmg.aea`**: victim opens an attacker-authored encrypted disk image (web download, AirDrop, email, USB). DiskImageMounter → DiskImages2 fires the GET on open. No Gatekeeper prompt because nothing executes. Quarantine xattr does not block it (proven with `com.apple.quarantine` set).
- **Lockdown-ON**: victim has Lockdown Mode enabled (the whole point). 0-click via iMessage BlastDoor passthrough → Messages auto-thumbnail → QuickLookUIService.xpc, or 0-click Spotlight auto-index → mdworker_shared → CGPDFService.xpc, or Mail/AirDrop auto-preview. The attacker PDF/font parser runs despite Lockdown.
- **Sandboxed XPC**: an App-Store-class sandboxed app does a `mach-lookup` to the daemon (cdpd, rapportd) and issues the request. Prove the sandbox is ACTIVE (run under `sandbox-exec` with an App-Sandbox-equivalent profile, or as a real signed sandboxed app — see CLAUDE.md Xcode-project preference).
- **Post-auth remote helper**: a remote peer completes a weaker/compatibility authentication mode, then sends normal protocol fields that ask an Apple helper to perform a filesystem/security-sensitive operation. The native-auth sibling is the baseline; it must perform the same operation as the resolved user and fail where that user lacks permission.

Static reach is not reach (§11). For the daemon/XPC cases you must actually issue the call and observe the effect, not cite a call graph.

## 6. VERIFY — capture the observable effect (Gate-0)

The side-effect IS the artifact. There is no panic IPS here; the runtime proof is the observable privileged action firing with attacker input. For each shape:

- **URL dispatch (CalendarUI)**: drive the EXACT app code path in-process against the real gadget (e.g. `test_gadget_chain.m` builds a real `EKUIConferenceURLGadget` + real `EKEvent` with `conferenceURL` set, calls the real `conferenceAction`). Confirm the URI dispatched: a `file://` opens TextEdit on the file, a `webcal://` adds a persistent calendar subscription, an `smb://` raises the Finder credential prompt. Visual confirmation, not a return code. Double-verify in three fresh terminals.
- **Outbound beacon (DiskImages2)**: stand up your own HTTP server, build the `.dmg.aea` with its URL pointing at it, `open` the file, capture the GET in the server log WITH the attacker URL and identifying headers (`User-Agent: DiskImageMounter/1 CFNetwork/... Darwin/...`). 302 → second GET proves cross-port SSRF. The captured request is the artifact.
- **Parse-under-Lockdown (Lockdown)**: in one process, after `_CGEnterLockdownModeForPDF`, call `CGPDFDocumentCreate` directly → must return NULL (proves the gate works). Then run `QLThumbnailGenerator` on the same PDF → produces a thumbnail (e.g. 198x256) → proves the XPC sibling bypassed the gate. The side-by-side gate-works / bypass-succeeds output in one run is the artifact. (Verify on real Lockdown-ON, not only the `CGEnterLockdownModeForPDF` simulation — note the gap if you can't reboot.)
- **Returned privileged data (cdpd)**: issue `fetchEscrowRecordDevicesWithContext:` from the sandboxed PoC, capture the returned CDPDevice records, and CROSS-CHECK the SHA-256 recordIDs against `otctl status` trusted-peer hashes. The match proves you got real Octagon escrow data, not a no-op default.
- **Root helper file read/write (Screen Sharing-class)**: capture the helper launch identity and the resulting filesystem effect. Minimum artifact: native-auth baseline denies the protected path as the authenticated UID; legacy/compatibility credential run causes protected bytes to be returned or a root-owned new file to appear with remote-controlled name/mode/content. Treat a helper UID log alone as reached-but-not-proven until the protected readback or root-owned state exists.

### §10 public-capability differential (do this every time — it is what kills most of these)
Run the public-API / shell equivalent as the SAME uid and prove the effect is NOT otherwise obtainable:
- CalendarUI `file://`: a non-priv user can already `open /etc/passwd` from a shell → ZERO net capability → this variant is dead. `webcal://` ≈ user adding an RSS-style subscription → weak. `smb://` is the only one with a credential-theft angle (NTLM hash to attacker SMB), and even that needs 3 layers of social engineering. This differential is exactly why CalendarUI FOLDED. Run it before you invest.
- cdpd escrow: confirm the sandboxed uid cannot get the escrow recordIDs via any public API (`otctl`/`ManagedConfiguration` are entitlement-gated for the real data) — the cross-checked SHA-256 match against trust-graph hashes IS the proof of net-new capability.
- DiskImages2: the differential is "a passive file triggers an outbound network request with no user awareness" — not equivalent to a user-initiated browser request. That distinction is the capability.

### reached-but-aborted is NOT privilege
Dispatching the selector / reaching the sink is not the bug. The mutation/effect must be observed. The cdpd state-oracle addendum is the cautionary tale: 5 selectors (`cliqueStatusForContext`, `circleStatusForContext`, `isOTEnabledForContext`, `shouldPerformRepairForContext`, `shouldPerformAuthenticatedRepairForContext`) DISPATCHED through the same default-YES bypass but returned uniform `status=0 err=0` because a sandboxed caller cannot supply a valid altDSID. Ground truth `otctl status` showed Octagon **Ready / isOTEnabled=1**, so the reported `isOTEnabled=0` was a provably-false no-op, not a leak. The escrow path is valid precisely because it resolves the account daemon-side and returns data that cross-checks. Rule: a default-YES / nil-fallthrough that REACHES a selector returning attacker-supplyable zeros is reached-but-aborted, NEG. Only ship it when the returned bytes are real privileged data the caller could not otherwise get.

## 7. Impact / tier

- URL-scheme / nil-fallthrough alert bypass: usually **Tier-D** at best, often NEG after §10 (user can already `open` most schemes). Marketable only if a scheme yields credential theft (`smb://` NTLM) or persistent state (`webcal://` subscription) — and even then the trust-frame argument is the whole case.
- AEA URL injection (forced beacon + SSRF + `file://` dispatch, no data extraction): **Tier-D**. The capability is "passive file → silent outbound request"; no RCE, no privesc, no TCC bypass.
- Lockdown-Mode parser bypass: **Tier-A**. It defeats a marquee security feature and re-opens the entire attacker-PDF/font 0-click surface for the users who opted into Lockdown. This is the high-value member of the class.
- `hasEntitlement` default-YES escrow leak: **Tier-C** (privileged-info leak from App Sandbox; escrow recordIDs = Octagon identity-key hashes, real targeting/trust-graph data).
- rapportd browse / AWDL activation: **Tier-D** (forced AWDL, battery drain, nearby-device enumeration), **Tier-C** only if nearby-device tracking is treated as sensitive.
- Root helper authority confusion: **Tier-B/A** when a weak remote credential writes security-sensitive root-owned state or reads protected contents that the resolved user/native-auth baseline cannot access. If the only effect is a file the same user can already read/write, §10 kills it.

Lead the report with the proven capability, no hedging. If the only proven thing is "the selector got called", do not submit.

## 8. KNOWN WALLS (verified dead ends — do not re-walk)

- **file-metadata / open-a-file is policy-dead.** A scheme/sink whose worst case is "open a world-readable file the user could open anyway" has zero net capability. CalendarUI `file://` died here; `webcal://`/`ssh://`/`vnc://` are nuisance-tier. Run §10 FIRST and fold early if the public-API equivalent gives the same effect.
- **reached-but-aborted ≠ privilege.** A bypass that DISPATCHES the privileged selector but the selector returns attacker-supplyable zeros / a late-stage error is NEG. The cdpd state-oracle (uniform `status=0` with ground-truth `isOTEnabled=1`) was submitted in error and created standing risk. Cross-check returned data against ground truth (`otctl status`, readback) before claiming a leak.
- **AEA auth_data IS HMAC-authenticated — the MITM-swap variant is DEAD.** Empirically verified on 26.4.1: a one-byte tamper of the URL inside auth_data triggers `0xde108400 HMAC` and decryption aborts before the URL is consumed (profiles 1/3/5 all cover auth_data; 0/2/4 add ECDSA on top). So you CANNOT MITM a legitimate downloaded `.dmg` and swap `com.apple.knox.url`. Only the **attacker-authored** `.dmg.aea` survives (attacker controls the key, HMAC verifies) — and that gives no net-new capability for KKMS because the attacker already controls the whole archive, and `writeHexKeyToBuffer:` enforces a rigid 64-hex / 32-byte constraint with no overflow. The WKMS path stays in play because it fires on the attacker-authored archive at 1-click; the KKMS path is fully dead. "AEA auth_data may not be authenticated" was the original hypothesis and it was WRONG — assume it IS authenticated and design the attacker-authored-archive path instead of an MITM path.
- **KKMS DAW-token gate.** `KKMSKeyWithURL:` requires `newDawTokenWithError:` → spawns `/usr/local/bin/appleconnect` (Apple-internal, absent on stock) → unreachable externally. Don't build a PoC on the KKMS path.
- **Lockdown simulation gap.** `_CGEnterLockdownModeForPDF` sets the same internal flag the entitlement does, so it's functionally equivalent for the PoC, but Apple may want a real Lockdown-ON repro (requires reboot). State the gap if you ship the simulated version.
- **Default-deny entitlement checks are fine.** Most daemons `hasEntitlement` correctly returns NO on a missing entitlement (cdpd bits 2/5/6, sbd returns 4099, akd has no defaults-YES). Only the default-YES outliers are findings. Don't report a daemon that correctly denies.
- **Consent/alert-SUPPRESSION sinks are display-bound = DEAD on a headless host (2026-06-06).** A Shape-D/A sink whose effect is "skip the consent/permission ALERT" (not "return privileged DATA") cannot produce a Gate-0 artifact headless: the only impactful proof is the privileged action firing WITHOUT consent (screen frames captured, mic opened), which needs a WindowServer/display the headless box lacks; the headless-observable os_log "skip alert ..." decision line is reached-but-aborted (§6/§8) = NEG. Concrete dead end: replayd `-[RPClient shouldSkipAlertWithContentFilter:]` ORs FIVE skip-the-consent-alert branches several of which need NO entitlement (`screenCaptureAlertEnabled` feature-flag-off → skip ALL; `hasAlertDefaultOverrideEnabled`; MDM-profile; contentFilter-from-picker) and `hasEntitlementToSkipTCC`/`hasEntitlementToSkipAlert:` — a real SCK no-prompt consent surface, but every payoff is unauthorized capture that is display-bound. **Reach-gate rule: before sweeping a sink, ask "is the effect RETURNED DATA or a SUPPRESSED ALERT?" Only returned-DATA Shape-D (cdpd escrow — XPC, daemon-side account resolve, cross-checkable vs `otctl status`) is headless-verifiable, and that instance is FILED. Skip consent-suppression sinks on a headless host; they need a GUI session + real capture to prove, not a static box.**
- **Sweep hits with no clean headless DATA leak (2026-06-06 derivation sweep, /usr/libexec ObjC `*hasEntitlement*` selectors):** dasd (scheduler, no privileged data), fskitd (fs client gate), sharingd (AWDL/nearby = needs wireless hw), locationd `connectionHasEntitlement` (needs a live location fix, unavailable on a wired headless Mac), replayd (display-bound, above). None yields a no-external-dependency headless cross-checkable data leak. The cdpd escrow-DATA pattern remains the only clean Shape-D and is FILED → a NEW headless-verifiable privileged-sink needs a daemon that returns attacker-uncoverable DATA over XPC with daemon-side resolution, not yet found beyond cdpd.
- **Identity/account daemons use plugin-delegated DEFAULT-DENY — skip them in the Shape-D sweep (2026-06-06, accountsd extended the /usr/libexec set).** accountsd (`AccountsDaemon.framework`, DSC-only, extract via `ipsw dsc extract` then `ipsw macho disass --force --vaddr`; NOTE DSC-by-vaddr disass returns empty and otool/nm cannot rebase the extracted-dylib objc ptrs — only `ipsw macho disass --force` on the extracted file works) gates account-DATA access at `-[ACDAccessPluginManager authorizeAccessToAccountsOfType:forClient:store:completion:]` @`0x1a4fb8148`: it resolves a **per-account-type authorization plugin** via `_authorizationPluginForAccountType:` and `cbz`→NSError-deny when NO plugin exists (default-DENY), then delegates the real decision INTO the plugin. `-[ACDClient hasEntitlement:]` @`0x1a4fba170` is a locked `_entitlementChecks` dict lookup → `valueForEntitlement:`→`boolValue`; absent key → nil → NO (deny). `authorizationForClient:accountType:` is a stored-grant lookup, not a live default-allow. **DERIVATION DISCRIMINATOR: a daemon whose authorize-entry DELEGATES to a per-type/per-plugin handler (or returns NSError/deny on the not-found branch) is correctly-gated default-deny — do NOT extract-and-grind it. The cdpd win was special because cdpd RESOLVES THE ACCOUNT AND RETURNS DATA INLINE with a default-YES entitlement mask; only daemons matching that inline-resolve-and-return shape are worth the extraction. Identity daemons (accountsd, and by structural analogy IDS/apsd/AccountsDaemon-class) match the delegated-default-deny shape, not the cdpd shape.** This is the 3rd consecutive privileged-sink Shape-D NEG on a static headless host — treat Shape-D as a repeated WALL until a daemon with the cdpd inline-resolve shape is actually spotted; do not re-run generic `*hasEntitlement*` sweeps.
- **CVE-2026-43760 exact Screen Sharing file-copy bug is patched and already credited.** Do not re-hunt that instance. Hunt Shape-F siblings: other helpers and services where a weaker credential class keeps root while the native/account path correctly drops privileges. A dead verdict on such a service must include helper identity per credential class plus a denied-baseline for the requested operation.

## End-of-finding loop

After each concrete result (gate located, sibling confirmed ungated, effect captured, or wall hit), append a one-line entry to memory via `appleworm-mem` so progress survives the context boundary:

```
appleworm-mem workspace -lead <leased-lead-key> -fact "<sink> via <ungated-sibling>: gate=<name on blessed path> absent on <sibling>; controlling field=<field>; effect=<captured side-effect or WALL:<reason>>; tier=<T or NEG>" -source skills/privileged-sink-gap/SKILL.md
```

One entry per result, as it lands — not batched at the end. Re-derive the candidate sinks (Section 2) for the next surface; do not stop to ask where next.
