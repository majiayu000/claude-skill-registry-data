---
name: attack-surface-map
description: >
  Use at the START of a hunt to choose WHAT to attack by mapping the reachable attack surface at runtime — prioritizing 0-click delivery boundaries (QuickLook/Spotlight/BlastDoor/Mail/AirDrop) but keeping non-0-click classes (privesc, sandbox escape, TCC, races) in scope — then mapping the parser behind each boundary (ANY format, ANY location, dyld cache OR on-disk bundle) and handing it to the matching deep-dive skill. Flexible: nothing hardcoded, discover boundaries + parsers live. Counters two failure modes — a fixed framework target list, and over-focusing on what CHANGED.
phase: threat-model, entrypoint-discovery
entrypoint_types: quicklook, spotlight, blastdoor, mail-preview, airdrop, notificationcenter, icon-service, xpc, mach, iokit, hardware-descriptor, network-daemon, app-bundle, profile-mdm, apple-intelligence
prerequisites: appleworm_pass_provenance
chains_with: lead-brainstorm, feedback-loop-optimizer, appleworm-completeness-audit
gate_artifacts: threat_model_packet, entrypoint_packet
default_oracle: runtime-enumeration
validator_roles: scope-checker, reachability-checker
negative_policy_traps: fixed-target-list, changed-surface-only, no-distinct-victim
---

# Attack-surface map — pick the target by reachability, not by a baked list

Two anti-patterns this exists to kill:
1. Working from a FIXED list of frameworks/formats (image+EXR+USD only). That list is why the H.264 0-click was invisible for months — the decoder is an on-disk bundle nobody listed.
2. Over-focusing on CHANGED surfaces (the variant diff). The diff is an ADDENDUM. An unchanged parser behind a 0-click boundary is a prime target.

Before broad macOS internals / red-team / privesc / TCC / SIP / system-extension work, read `skills/macos-internals-redteam/SKILL.md`. It imports current Apple docs, Apple source/security research, MITRE macOS coverage, Microsoft SIP/TCC case studies, and OBTS/Objective-See training methodology into concrete APPLEWORM boundary checks.

## Step 1 — enumerate the delivery boundaries (live, not from memory)

Rank by reachability without user interaction. 0-CLICK first (highest payout), then the rest — 0-click is a priority, NOT a gate.

- **0-click (prioritize):**
  - QuickLook thumbnails/previews — ANY UTI: image, MOVIE (.mp4/.mov), doc (PDF/iWork), 3D (.usd*/.scn), archive. Enumerate generators: `qlmanage -m` and `/System/Library/QuickLook/*.qlgenerator` + third-party `~/Library/QuickLook`. Trigger headless: `qlmanage -t -s 512 -o <out> <file>` (bound + pkill).
  - Spotlight importers — `mdimport -L` lists every `.mdimporter`; each parses a file class with no interaction (`mdimport <file>`). mdworker is the victim.
  - Safari/WKWebView privacy side effects — page load with Private Relay or `WKWebsiteDataStore.proxyConfigurations` enabled; then candidate browser features (`dns-prefetch`, WebAuthn Related Origin Requests, WebTransport, and siblings) that emit DNS/network traffic outside the policy. Artifact is authoritative DNS/server/proxy logs. Load `skills/webkit-proxy-privacy-leak/SKILL.md`.
  - BlastDoor (iMessage), Mail/Messages preview, AirDrop, NotificationCenter, icon services, AddressBook/Calendar auto-parse, CoreText/font auto-layout, USB/Bluetooth/NFC/Thunderbolt descriptor parse on attach, captive-portal/WebKit prewarm, mDNS/Bonjour, …
  - This list is ILLUSTRATIVE, never closed. Discover others live: dump UTI→handler bindings (`lsregister -dump`), list services that auto-parse incoming data (LaunchServices, XPC, login items), and ask of any process: does it ingest attacker-influenced bytes (a file, a frame, a packet, a peripheral descriptor) with NO user action? If yes, it is a 0-click boundary — add it. Never restrict to the names above.
- **Not 0-click (keep in scope):** App-Sandbox→uid (sandbox escape), uid→root (privesc), TCC bypass, file-read/confused-deputy, race/TOCTOU at privilege transitions, ASLR/info-leak. A strong grounded lead here beats a weak speculative 0-click one. For a CLASSIC in-kernel IOKit user client (IOServiceOpen + selectors — IOSurface/AGX/IOHIDFamily/AppleKeyStore/accelerators), reach + characterize the gate via `iokit-userclient-reach` before calling any selector walled: a `kIOReturn` refusal is usually setup/state/single-opener, not a wall (a `BadArgument` on junk is a GREEN LIGHT). This is DISTINCT from a DEXT (AMFI-gated, device-served only → `device-served-parser`).

### Semantic differentials — same operation, different authority

Map services that offer the same operation through multiple credential or policy paths. Compare native/account auth vs legacy/compatibility auth, entitled vs unentitled callers, sandboxed vs unsandboxed callers, and helper processes launched for each path. The lead shape is a security-sensitive operation that succeeds only because the weaker path inherited stronger authority. Evidence anchor: Screen Sharing CVE-2026-43760, where legacy VNC-password file-copy helpers kept root authority for remote-controlled paths/bytes while native Screen Sharing auth used the resolved UID. Do not re-hunt that patched instance; add sibling remote-management/file-transfer/helper services to the map and verify with denied-baseline side effects.

### Dynamic compound surfaces — old bug class plus new lifecycle

For every mapped family, include a quick "compound" column before ranking: lifecycle phase, mutable state, and later consumer. The target shape is a primitive that looks ordinary in isolation but crosses a second Apple trust boundary after the first parser/handler succeeds.

- **Lifecycle phases:** boot/init, install/update, first launch/migration, profile/MDM apply, archive/package extraction, device attach, server reply handling, cache/index build, observability/log upload.
- **Mutable state:** `/var/db`, preferences, LaunchDaemon/KeepAlive config, package receipts, quarantine/xattrs, TCC.db, app/group containers, Spotlight/QuickLook caches, trust/attestation metadata, log filters.
- **Later consumers:** launchd, root daemons, tccd/syspolicyd/amfid, mdworker/QuickLook, network clients, telemetry/log forwarders, Apple Intelligence/PCC request processors.

Example evidence anchor: CVE-2026-20685 chained PCC cryptex archive traversal during `darwin-init` into a persistent config write later consumed by `splunkloggingd`; the impact came from the cross-phase consumer and attestation gap, not from "path traversal" alone. Apply the same lens to every surface: if a structurally valid payload both passes the normal pipeline and plants state another Apple component trusts, promote it above a single-leaf parser guess.

### Structural fix 2026-08-05: previously invisible surface categories

The following categories were NOT on the active surface map and caused misses (e.g., CVE-2026-28931 in the NFS kernel client). They must be enumerated explicitly on every pass:

- **Kernel network filesystem clients** — NFS, SMB, AFP, WebDAV, iSCSI. A hostile or impersonated server sends replies that the kernel parses during mount and I/O. Load `memory-snapshot/project_nfs_client_underflow_cve_2026_28931.md`; use `skills/filesystem-kext/SKILL.md` extended for network replies; build hostile server harnesses.
- **Kernel-resident local filesystem kexts** — `cd9660`, `msdosfs`, `udf`, `hfs`, `exfat` (legacy kext fallback). Mount a crafted image and target the kernel parser. Recent miss: CVE-2026-64698 in `cd9660`.
- **Network daemon clients** — Mail (IMAP/MIME/Exchange), Calendar/Contacts/Notes (CalDAV/CardDAV), iCloud/CloudKit sync, Find My, apsd. The attacker presents a malicious server; the client parses replies. Historically under-audited compared to server-side daemon parsers.
- **Pre-auth network daemons** — SSH, Screen Sharing/VNC, racoon/IPSec, VPN daemons. Load `skills/auth-bypass/SKILL.md` and do NOT hand-wave a `dead` verdict without the auth-state-machine checklist.
- **Post-auth remote-management helpers** — Screen Sharing/ARD/Remote Management/file-transfer helpers reached after a legacy password, guest token, pairing secret, or MDM credential. Load `skills/auth-bypass/SKILL.md` and `skills/privileged-sink-gap/SKILL.md`; compare helper UID/GID/entitlements per credential class and require a denied-baseline effect.
- **Model I/O glTF importer state** — `.gltf` / `.glb` accessors, animations, bufferViews, and mesh primitive indices parsed by Model I/O/libusd_ms and consumed by `usdcat`, QuickLook, Spotlight, or first-party apps. Load `skills/modelio-gltf-state/SKILL.md`.
- **Browser privacy policy coverage** — Safari/WKWebView proxy and Private Relay policy must cover every page-triggered subresource, DNS, credential, and transport mechanism. Load `skills/webkit-proxy-privacy-leak/SKILL.md`; verify with same-run proxy baseline plus direct-egress server/DNS logs.
- **First-party app bundles** — Maps, Mail, Messages, Calendar, Photos, Safari, Finder, System Settings. Each app has URL schemes, extension points, and entitlement/sandbox-policy gaps. Recent miss: CVE-2026-64738 in Maps.
- **Kernel network stack / socket options / packet filters** — local sockopts, `necp`, content filters, IPv6 extension headers. Lower priority than filesystem clients but within scope.
- **System configuration / MDM / profiles** — configuration profiles, MDM commands, software update catalogs.
- **Hardware interfaces beyond USB FTDI** — USB mass storage, USB CDC/NCM/ECM, USB audio/video, USB HID, Thunderbolt/PCIe, smart cards, SEP, biometrics.

Run `scripts/discover-surfaces.py` to enumerate loaded kexts, XPC services, QuickLook generators, Spotlight importers, and network daemons; cross-reference against `data/reachable_parsers.tsv` and `memory-snapshot/project_*.md`. See the master inventory: `skills/attack-surface-map/SURFACE-INVENTORY.md`.

## Step 2 — map the parser behind the boundary (ANY format, ANY location)

For the chosen boundary, find what actually parses the bytes. It can be:
- a dyld_shared_cache dylib (ImageIO, CoreText, CoreMedia, VideoToolbox, AudioToolbox, PDFKit, libAppleEXR, libusd_ms, …), OR
- an on-disk Mach-O BUNDLE/plug-in the cache diff cannot see (`/System/Library/Video/Plug-Ins/*.bundle`, `/System/Library/QuickTime/`, `*.qlgenerator`, `*.mdimporter`, Spotlight importers).

Discover it at runtime: trigger the boundary on a sample, watch which processes/dylibs load (`sample`, `fs_usage` bounded, the crash `Binary Images`), or read the UTI→handler mapping. Do not assume a framework — confirm the leaf that touches the bytes.

## Step 3 — attack it (disasm + structure-preserving guided fuzzing)

Hand the (boundary, parser, format) to the matching deep-dive skill: image-codec-overflow, video-codec, usd-mesh-bounds, device-served-parser, integer-overflow-alloc, type-confusion-deserialize, info-leak-aslr, spotlight-importer-infoleak, privileged-sink-gap, sandbox-tcc-bypass, path-traversal-file-read, race-toctou, spoofed-injection. Method (see those skills): disasm the leaf + STRUCTURE-PRESERVING guided fuzzing (mutate a real sample so it stays parseable and reaches the deep parser), best combined. Never blind/random fuzzing.

If NO skill names your parser, that is NOT a reason to skip it — the per-format skills are conveniences layered on the GENERAL method. Read `harness-build` and build the harness yourself: reach the leaf via its framework software path, or dlopen the on-disk bundle and call its factory export for an in-process lab; write a format-structure-aware mutator for whatever container it is (parse its boxes/chunks/tables, mutate the count/size/index fields); capture FAR+registers in-process on the non-MTE M2. A 0-click parser with no dedicated skill is still a prime target.

The recurring memory-safety pattern across all these parsers: an attacker COUNT/SIZE/INDEX from the parsed stream bounds a copy/write by the parsed value instead of the destination capacity (only a lower-bound or no check). Confirm with the disasm (STORE at the faulting PC, attacker value, no caller clamp) — see integer-overflow-alloc.

## Appendix — App-Sandbox MIG/XPC mach-service surface (audited NEG, 25F80; re-diff on bumps)

The `application.sb` unconditional mach-lookup allowlist an App-Sandbox app can reach was fully memcpy-size-audited (26.5.1 / 25F80, arm64e): every reachable MIG/XPC routine re-validates size/count vs the received buffer before the copy → NEGATIVE for parser memory-safety. Don't re-grind it cold — re-diff these on a build bump:
- **notifyd / distnoted / cfprefsd / colorsyncd / MIDIServer / iconservicesagent / pbs:** 0 raw message-data copies (NSXPC / strlen / opaque forwarding).
- **diskarbitrationd:** 5 copies, all bounded (fixed `statfs`, `CFDataGetLength`-self, csel-clamped `__memcpy_chk`).
- **coreaudiod:** the HAL MIG parser lives in `CoreAudio.framework` `HALS_MIGServer`, NOT the daemon; `SetPropertyData` forwards attacker `inDataSize` into PAC'd per-property impls that `cmp inDataSize,sizeof(T)` + throw before store.
- **launchservicesd + LaunchServices.framework:** NSXPC / secure-coding; the lone `xpc_dictionary_get_data` path is `==0x20`-checked before a constant 32-byte audit_token copy.
- **WindowServer / SkyLight** (`com.apple.windowserver.active`, `iohideventsystem`): every variable-length MIG routine clamps msg count vs a hard limit AND descriptor/msgh size before copy (`__XOrderWindowList`<=0x400, `__XSetWindowWarp`<=0x800, `set_mesh_warp` re-clamps both dims independently).
- **ATS FontObjectsServer / HIToolbox TSM:** no classic-MIG demux (XType XPC / CF internals).

METHOD (reusable for any cache daemon): these live in the dyld shared cache — extract it first (otool-classic can't read cache-by-path). Use `dyld_shared_cache_extract_dylibs_progress` (dsc_extractor.bundle) pointed at the **Cryptex** cache `/System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e` (NOT `/System/Library/dyld`, which is shadowed/absent on 25F80). Source memories: `windowserver_mig` / `nsxpc_allowlist` / `daemon_xpc_auth` / `sandbox_daemon_audit`.

## Anti-pattern: over-folding after an internal audit (GATE 0c enforcement)
A prior internal `dead` / `fold` / `hardwall` / `neg` verdict on a component does NOT remove it from the surface map unless the verdict explicitly covers every relevant bug class and build. The two failure modes to guard against:
1. **Methodology/surface confusion.** If the audit only checked for dispatch-size overflows, the component is dead **for dispatch-size overflows**, not for race / UAF / command-buffer lifecycle / state-machine bugs. Before crossing a component off, state the exact bug class(es) attempted and the classes NOT attempted. Evidence anchor: `IOSurfaceAccelerator` / `AppleM2ScalerCSCDriver` was folded on macOS 26.5 / 25F80 after the dispatch-size audit found no variable-size selectors, but CVE-2026-64760 was a missing cross-field / lifecycle validation info leak in the same command path. The required (a)–(d) wall record now lives in `skills/known-walls/SKILL.md`.
2. **"needs-diff" / "needs-reach" stagnation.** A lead with no runtime artifact and no recent diff is not a wall; it is a deferred action item. Do not let `status: needs-diff` sit indefinitely. Either schedule the diff + reach probe within the current session, or downgrade it explicitly with a build-bounded reason and a concrete re-probe date.
**Action:** for every component on the advisory high-signal list that APPLEWORM has previously touched, load `known-walls` and verify the wall is scoped to a *methodology*, not the *surface*. If the wall record is missing the required (a)–(d) coverage list, re-probe with the missing methodology (hardware state machine, race, lifecycle) before accepting `dead`.

## Step 4 — the variant diff is an ADDENDUM

`appleworm-mem diff -old <N-1> -new <N> -top 25` when a fresh release drops: one extra lead source (a function Apple just patched + its unpatched siblings). A prior/tiebreaker layered ON TOP of the surface map, never the primary target list, and never a gate.

## Gate-0 + write-back

The crash must be in the DISTINCT boundary victim (QuickLookThumbnailsAgent, mdworker, VTDecoderXPCService, BlastDoor, …), not your PoC harness parsing its own file (boundary clause). Decode the faulting instruction (str=write, ldr=read=DoS). Then `${MEM} observe -lead <slug> -surface <boundary/parser> -strategy <...> -outcome crashed -far 0x... -evidence <ips>`, `${MEM} promote -format <fmt> -file <crasher>`, `${MEM} learn -surface <s> -claim "<which boundary reached which parser + the unbounded field>" -validated`.
