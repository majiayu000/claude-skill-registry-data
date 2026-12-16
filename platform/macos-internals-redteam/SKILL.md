---
name: macos-internals-redteam
description: Use for macOS internals, red-team, reverse-engineering, exploitation, and vulnerability-research surface selection. Converts source-backed Apple/MITRE/Objective-See/Microsoft/Project Zero learnings into APPLEWORM hunt heuristics while preserving Gate-0 evidence discipline.
---

# macOS Internals / Red-Team Research Import

Use this skill when a hunt needs broad macOS system understanding rather than a single parser recipe. The goal is to turn public internals and original research into APPLEWORM leads that can produce Gate-0 runtime artifacts on shipping macOS.

## Source Map To Refresh Before Deep Work

- Apple release/security ground truth: Apple release pages plus Apple Support security/update pages. For fresh drops, first confirm exact version/build and whether Apple says the point release contains security fixes.
- Apple Platform Security and Developer docs: SIP, App Sandbox, Hardened Runtime, notarization, System Extensions, DriverKit, Endpoint Security, entitlements, TCC-protected services.
- Apple source and security research: `apple-oss-distributions/xnu`, dyld/open-source releases, DiskArbitration / launchd / libdispatch where available, Apple Security Research posts on XNU memory safety (`kalloc_type`, SockPuppet case study).
- Original vulnerability research: Project Zero macOS/iOS/XNU writeups; Microsoft macOS SIP/TCC research (`powerdir`, `Shrootless`, `Migraine`, CVE-2024-44243); Objective-See / OBTS talks and trainings; Pwn2Own writeups with concrete sandbox/IOKit primitives.
- Behavior taxonomy: MITRE ATT&CK macOS matrix is a lead generator for boundary classes, not proof of vulnerability.
- Training sources: OBTS trainings/talks, Objective-See/OFTW, Jonathan Levin OS internals courses, and current macOS/iOS reversing courses are backlog sources; import only actionable heuristics tied to a boundary or primitive.

Reference URLs captured 2026-06-29:
- `https://developer.apple.com/news/releases/?id=06292026c`
- `https://support.apple.com/en-us/122868`
- `https://support.apple.com/en-us/127115`
- `https://developer.apple.com/system-extensions/`
- `https://developer.apple.com/documentation/endpointsecurity`
- `https://developer.apple.com/videos/play/wwdc2020/10159/`
- `https://opensource.apple.com/releases/`
- `https://github.com/apple-oss-distributions/xnu`
- `https://security.apple.com/blog/towards-the-next-generation-of-xnu-memory-safety/`
- `https://security.apple.com/blog/what-if-we-had-sockpuppet-in-ios16/`
- `https://attack.mitre.org/matrices/enterprise/macos/`
- `https://www.microsoft.com/en-us/security/blog/2022/01/10/new-macos-vulnerability-powerdir-could-lead-to-unauthorized-user-data-access/`
- `https://www.microsoft.com/en-us/security/blog/2025/01/13/analyzing-cve-2024-44243-a-macos-system-integrity-protection-bypass-through-kernel-extensions/`
- `https://objective-see.org/about.html`
- `https://objectivebythesea.org/v8/trainings.html`

## Convert Red-Team Knowledge Into Bounty Leads

Red-team technique names are not vulnerabilities. Convert each technique into APPLEWORM questions:

- Which Apple process, entitlement, XPC/Mach service, file provider, importer, extension, or daemon crosses a privilege/privacy boundary?
- What attacker-controlled input crosses that boundary: file bytes, URL, bundle metadata, entitlement-bearing child process, XPC object, Mach message, device descriptor, network frame, or user database state?
- What must the distinct victim show at runtime: crash IPS in victim, dtrace/log line with attacker bytes, denied-baseline side effect, TCC/FDA/Camera/Mic/Contacts/Location access, SIP-protected mutation, Target Flag capture?
- Is the class still in Apple bounty scope after known-walls: no file-metadata-only leaks, no DoS-only reports, no same-process library self-corruption, no SIP-off-only artifact.

## High-Yield Internals Heuristics

### 1. Entitlement-As-Attack-Surface

Special Apple entitlements are boundary hints. Prioritize processes with private or rootless/TCC-related entitlements that accept caller-controlled paths, bundles, helper names, command lines, environment, or database state.

Derivation:
- Enumerate entitlements from live binaries (`codesign -d --entitlements :- <bin>`, `jtool2 -ent`, or `csops` helpers).
- Grep for private/rootless/TCC/security-extension names: `com.apple.rootless.*`, `com.apple.private.tcc.*`, `com.apple.security.*`, `com.apple.developer.endpoint-security.client`, DriverKit/SystemExtension entitlements.
- Trace whether the entitled process spawns helpers, loads third-party bundles, consults `/Library/*`, accepts XPC paths, or mutates protected state without dropping privilege/entitlement.

Runtime artifact:
- SIP bypass: SIP-on target, before/after proof of SIP-protected operation that unprivileged/root-only baseline cannot do. SIP-off is only a lab artifact.
- TCC bypass: sandboxed or unprivileged denied baseline plus protected data/effect from the real service without prompt or entitlement.
- Privileged spawn: log/dtrace/proc tree showing the entitled Apple victim executed attacker-selected code/path or performed attacker-selected protected operation.

### 2. TCC Is A Database Plus Daemon Boundary

TCC bugs often hide in how services resolve identity and protected data. Hunt identity confusion, stale authorization, caller/audit-token mistakes, database path derivation, and privileged importers that read protected content on behalf of a sandboxed caller.

Do:
- Build a denied baseline first: direct open/API from sandboxed App-Store-class app must fail.
- Test real protected classes: Camera, Microphone, FDA/file contents, Contacts, Calendar, Photos contents, Location, Screen/Input Monitoring where applicable.
- Treat `TCC.db`, `tccd`, Directory Services, Spotlight/mdworker, QuickLook, Photos/MediaAnalysis, Siri/Apple Intelligence caches, and app-group/container resolution as identity-boundary surfaces.

Do not:
- Repackage file metadata, paths, timestamps, recent-items, or xattrs as protected data. Known-walls says Apple rejected that class.
- Use same-process fake databases/contexts as final proof. They can explain mechanics, never satisfy Gate 0.

### 3. System Extensions / DriverKit / Endpoint Security Are Privileged Boundaries

Apple moved many kernel-adjacent capabilities into user space. That creates XPC/Mach entitlement surfaces with high impact but a different proof shape than old kext bugs.

Hunt:
- ES clients and system-extension management paths that trust bundle metadata, team IDs, extension identifiers, or path resolution.
- DriverKit user clients and dext daemons that accept untrusted device descriptors, HID reports, USB/Serial/NIC frames, or app XPC calls.
- NetworkExtension/content-filter paths where privileged daemons parse untrusted network configuration, DNS/proxy rules, or provider bundles.

Proof:
- Prefer default-runtime user-space victim artifacts. If a kernel panic is involved, isolate with `verify-vm -sip-off` or an explicit `-base`; defensive panics are NEG unless they produce a real privilege/security bypass primitive.

### 4. Exact Point-Release Diff Before Beta Look-Ahead

For a fresh update, the first variant pass is exact N-1 -> current build. Beta look-ahead is secondary.

Workflow:
- Confirm current build (`sw_vers`) and Apple release/security page.
- Use current live dyld cache as the new side; use a full prior IPSW/decrypted cache as old side.
- If the prior full cache is missing, extracted Mach-O pairs are acceptable only for triage. Label output `TRIAGE_NOT_FULL_DYLD_DIFF` and do not let APPLEWORM treat it as complete coverage.
- Remember dyld-cache blind spot: many high-value parsers are on-disk bundles (`/System/Library/Video/Plug-Ins`, QuickTime, qlgenerators, mdimporters, dexts). Diff these directly.

### 5. XNU / IOKit / Kernel Primitive Quality Bar

Apple's allocator hardening means "kernel crash" is not enough. kalloc_type and related hardening raise the bar for UAF/type-confusion exploitation; push for attacker-controlled reuse, leak, or deterministic state change.

Require:
- Exact user-client selector / external method ABI, struct sizes, scalar/struct IO directions, and caller trace.
- Decode read-vs-write at the faulting instruction. `ldr` OOB read is an info-leak only if you steer it to secret data and surface the bytes; otherwise NEG/DoS.
- For UAF: lifetime control, reclaim strategy, type compatibility, and proof that exploitability survives default runtime mitigations.
- For kernel panics: show corrupted state, attacker-controlled register/value, or security bypass. Assertion/fail-stop/watchdog panics are NEG.

### 6. Reverse Engineering Workflow

Use stable tooling before bespoke scripts:
- Extract live dyld-cache images with `ipsw dyld extract <cache> <image> --output <dir>` when on-disk framework stubs are missing.
- Use `nm -m`, `otool -Iv`, `symbols`, `dyld_info`, `swift-demangle`, class-dump/ObjC metadata, and `ipsw dyld macho --symbols --starts` where available.
- Compare by function body size/hash/disassembly. Size-only deltas are triage; disassemble the changed function and identify the added guard, changed bound, or new entitlement/audit check before fuzzing.
- Tie a diff leaf to a reachable boundary before building PoCs. Static patch diff without runtime reach is not a finding.

### 7. Use ATT&CK As A Coverage Checklist, Not Payload Guidance

Map macOS ATT&CK techniques to Apple boundary audits:
- Persistence -> launchd, login items, BackgroundTaskManagement, SMAppService, configuration profiles, MDM/profile daemons.
- Privilege escalation -> XPC/Mach services, helper tools, PackageKit/installer, disk/storage daemons, system extension management, auth plugins.
- Defense impairment -> SIP/rootless, AMFI, Gatekeeper/notarization, XProtect, Endpoint Security, TCC, system logs.
- Credential/collection -> Keychain, iCloud/CloudKit, Contacts/Calendar/Photos/Location, Spotlight/QuickLook/metadata importers.

Only continue if you can show an Apple-delivered boundary incorrectly grants data, code execution, persistence, or protected mutation.

## Source-Backed Import Notes

- Apple says macOS 26.5.2 provides security fixes; for APPLEWORM this means exact 26.5.1 -> 26.5.2 diff is the primary pass before 26.6 beta look-ahead.
- Apple System Extensions/DriverKit docs frame DriverKit, NetworkExtension, and Endpoint Security as user-space replacements for kernel-level functionality. Treat them as privileged user-space attack surfaces.
- Apple Endpoint Security guidance describes notify/auth event streams replacing older kernel authorization approaches; hunt products/daemons around ES as entitlement-bearing brokers.
- Apple XNU source tree documents `osfmk`, `bsd`, `iokit`, and `security` as major subsystems; use source to map structs/constants, but still verify shipping binaries because source can lag point releases.
- Apple XNU memory-safety research defines temporal/spatial/type/initialization classes and shows mitigations are intended to make generic exploitation unreliable. APPLEWORM should therefore score primitive quality, not just crash novelty.
- Microsoft's SIP/TCC research shows a productive pattern: monitor specially entitled Apple processes, especially ones that spawn child processes or trust filesystem bundles/Directory Services/TCC state.
- Objective-See/OBTS trainings are useful because they emphasize current macOS/iOS internals, reversing, malware analysis, and tool-building. Import their methodology as current-release tooling habits, not as report evidence.

## Gate Discipline

This skill expands where APPLEWORM looks; it does not relax gates. Every candidate still must clear known-walls, verify-on-target, apple-verify-gates, apple-red-team, and Target Flag rules where applicable.
