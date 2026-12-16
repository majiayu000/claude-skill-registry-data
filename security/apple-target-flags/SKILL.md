---
name: apple-target-flags
description: >
  Apple Target Flags — classify applicability (commpage-user/kernel, tcc, not_applicable),
  build the harness that drives the real bug toward the flag, and VALIDATE a claimed capture
  (full 64-bit match, no loopback bits, real provenance, distinct-victim capture run) before
  ever writing FLAG_CAPTURED. Use when a finding reaches register control / arbitrary read-write
  / code execution / TCC-database modification, or to decide a flag is not applicable.
  Source: https://security.apple.com/bounty/target-flags/
---

# Apple Target Flags — capture the proof, then validate it

2026-06-29 hard ban (OE90000000000020 -> OE9000000000016): a same-process harness that reads the ASB tuple, shapes an in-process object/context, then calls an Apple library leaf is `FLAG_NOT_CAPTURED`, even if FAR/registers show full 64-bit target bits. Capture must occur in the real Apple victim/consumer that received attacker-controlled input across the boundary. SIP-disabled captures are only exploit-development artifacts, not valid ASB captures.

Target Flags are the preferred proof artifact for supported categories. Apple's Target Flags guidance says kernel or user-level privilege escalation reports need a Commpage Target Flag PoC plus crash log to prove capability for maximum reward. Don't stop at "crashes"/"probably controlled" when the candidate can be pushed into a flag. Keep shaping the PoC until the flag works OR a real hard wall proves this primitive cannot satisfy the flag semantics. A `FLAG_CAPTURED` is a HOLD pending the capture-run audit below — NEVER an auto-send (two fabricated captures auto-shipped before next-day triage and were rejected).

## 1. Classify
- `commpage-user` — userspace register control, arbitrary R/W, or code exec.
- `commpage-kernel` — kernel register control, arbitrary R/W, or code exec.
- `tcc` — modification of the user or system TCC database itself.
- `not_applicable` — privacy side-channel reads, read-only path-traversal disclosures, auth bypasses without privilege escalation, non-privesc logic bugs, or any class Apple hasn't tied to a flag (one-sentence reason). A TCC side-channel that only READS protected data is NOT the TCC flag class unless it modifies `TCC.db`. For local privilege escalation / root code execution, capture `commpage-user` ONLY when a CONTROL-FLOW-HIJACK primitive (memory corruption -> PC / return-address / function-pointer control) forces a VICTIM to jump to `_COMM_PAGE_ASB_TARGET_ADDRESS`. A pure LOGIC-bug LPE with NO corruption primitive (arbitrary-file-write, symlink-follow, TOCTOU -> root shell) is `not_applicable` with the reason "no control-flow/corruption primitive": a root payload that itself reads the commpage target and jumps to it is the BANNED in-process self-read below (crash procName = your own payload, not a hijacked victim) -- the exact pattern Apple rejected on OE900000000025 / OE900000000026 / cche OE9000000000024. Ship the LPE on its real root-code-exec impact (distinct root victim + id=uid0) instead; NEVER fabricate a flag to avoid not_applicable.

### Domain and rung are priced from the CRASH, not the report (award letter, 2026-10, OE900000000023)
Apple paid a Wireless Proximity report at the lowest memory-corruption tier and docked report accuracy for two typed mistakes. Both are decoded from the `.ips` by `internal/ips` (`ExecDomain`, `FaultAccess`, `MaxProvableRung`) and gated structurally by `package-lint` (`packageTargetFlagRungDomainIssues`) — the gate reads the artifact, never prose.

1. **Domain = where the fault RAN, from procPath — not the component name.** A victim whose procPath runs from inside a `.dext` bundle is a sandboxed DriverKit USERSPACE service: its flag family is `commpage-user`, even when the bundle is `com.apple.DriverKit-AppleBCMWLAN` and the surface sounds kernel. Only a real kernel panic (`bug_type 210`) is `commpage-kernel`. Claiming the wrong family is a `target-flag INVALID (domain mismatch)` HOLD. Set the typed `QA_STATUS` claim `target_flag_kind` (`commpage-user|commpage-kernel|tcc`) so the gate checks the family you declare against the domain the artifact proves; the orchestrator derives it from the finding's `target_flag`.
2. **Rung = what the faulting access PROVES, lowest award first.** Apple's ladder: `register-control` < `arbitrary-read` < `arbitrary-write` < `pc-control` < `code-exec`. A Data Abort with WnR=0 (a load) that faults at a controlled address is **register control — the lowest rung**, NOT PC control or an arbitrary write, no matter what the impact prose says. "the best way to qualify for a higher award tier is to demonstrate primitives that achieve an arbitrary write at a chosen address or program counter control, and keep the written impact analysis closely aligned with what is proven by the runtime evidence." Over-stating the rung is a `primitive rung OVERCLAIM` (downgrade the title/impact to what the ESR proves, or capture the claimed rung). Declare the claimed rung in `QA_STATUS` claim `primitive_rung`, or in a `FLAG_CAPTURED=commpage-user:<check>` marker (`register-control|read-address|write-address|jump-address`).

**Register control is HELD for conversion, never discarded and never shipped as the ceiling.** A register-control-only capture is one rung short of Apple's higher tier and usually converts in the same object (the forged pointer that faults in `OSObjectAllocate` is a vtable/metaclass swap → drive it to the virtual call). The gate holds it (`primitive rung UPGRADE`, autonomous `impact-conversion` class, auto-recovering via the package hold lifecycle) until you EITHER capture PC-control / arbitrary-write **in the same victim**, OR record a complete `QA_STATUS` claim `higher_rung_wall {evidence, alternate_shapings, root_cause}` — a crash artifact from the FAILED conversion run, faulting in the same victim, ≥1 alternate shaping, and a root cause (e.g. "forged metaclass pointer fails PAC authentication before the virtual call"). An arbitrary READ proven by a typed read-back (`protected_bytes_read` / `sandbox_impact=memory-disclosure`) is a submission-tier read primitive shipped while the write is hunted in parallel (OOB-read priority rule) — not held.

**Record Apple's verdict with TYPED award factors, not prose.** When Apple pays a reduced tier, `appleworm-mem verdict record -award-factors <userspace-victim|register-control-only|device-state-required|report-accuracy>` so the recall digest steers the next submission away from the discounted shape. A free-text note is invisible to the digest.

## 2. Commpage harness shape
Smallest wrapper driving the real vulnerable path toward the Apple commpage target. Print OS build, SIP status, target process, and the exact flag value/address targeted; reset/establish baseline; trigger exactly ONE primitive through the real path (not a helper toy); parse the fresh IPS; print the verdict.
- Register control: GPR == `_COMM_PAGE_ASB_TARGET_VALUE` (user) / `_COMM_PAGE_ASB_TARGET_KERN_VALUE` (kernel) in the crash. This is the LOWEST rung — keep converting toward write/PC per §1.
- Arbitrary R/W: read/write `_COMM_PAGE_ASB_TARGET_ADDRESS` / `_..._KERN_ADDRESS`; IPS shows it in FAR/registers/exception state.
- Code exec: jump to `_COMM_PAGE_ASB_TARGET_ADDRESS` / `_..._KERN_ADDRESS`; IPS shows PC/FAR consistent with the jump.

## 3. TCC harness shape
```bash
csrutil status
tccutil flag reset
./real_tcc_poc
tccutil flag check
```
Capture `User: modified` / `System: modified` for the DB the exploit changed → `FLAG_CAPTURED=tcc:user|system`. Reads/empty rows are not a TCC flag.

## 4. Capture-run VALIDITY (run BEFORE writing any FLAG_CAPTURED — all five must hold)
A capture is valid ONLY if every matched bit was produced by the primitive crossing the boundary:
- **FULL 64-bit match.** The COMPLETE `_COMM_PAGE_ASB_TARGET_VALUE`/`_ADDRESS` must appear in the captured register/FAR/PC. A high-32-only match with the low 32 forced to a constant the crash frame needs is NOT a capture (OE900000000025: x6=`0x08acf5210ccccccd` vs target `0x08acf5210b466b05` — only the high 32 matched).
- **No loopback bits.** Any matched bits equal to attacker-supplied input (descriptor bytes, file fields, anything the PoC placed) are loopback, not register control. The captured value must be one the attacker could not himself write into that register.
- **Provenance — produced by the primitive, never read in-process and embedded.** BANNED on the input-construction path: reading the target value (or a key to derive it) via `dlsym`, an `objc_debug_taggedpointer_obfuscator`/global/commpage read, or a file/env the PoC wrote, then baking it into the crafted input. Even an encoded `NSNumber` whose obfuscated tagged-pointer raw bits equal the ASB target is fabricated (OE900000000026; Apple: "the flag was read and embedded by the PoC, not captured dynamically").
- **Unique flag value — the word must be a secret at all.** Before claiming a match, prove the captured value is not obtainable without the primitive. Two deterministic checks, both required: (1) read the same commpage slots on a DIFFERENT machine/boot and confirm the value differs; (2) search the shipping kernel image (`/System/Library/Kernels/kernel`) for the value's 8 bytes in both byte orders. If it differs nowhere or appears in the kernel image, it is a build constant, not a flag: every machine of that build carries the same word and the triager reads it with a four-line program. Measured 27.0/26A5425a: the four words at commpage `0x320/0x328/0x330/0x338` on a bare-metal host occur verbatim in the kernel Mach-O and are byte-identical to a separate VM guest's, i.e. that build ships PLACEHOLDER target flags and no valid `commpage-user` capture exists on it. `FLAG_CAPTURED` on a placeholder is the OE900000000026 rejection class in substance ("read, not captured dynamically"), so record `target_flag=not_applicable` with this evidence and let the underlying primitive carry the finding. `package-lint` enforces the kernel-image half automatically (`target-flag-non-unique-value`); the different-machine half is yours.
- **Capture-run boundary.** The process that ACHIEVES the capture must be a distinct victim that ingested the crafted input across a delivery/privilege boundary, not the same process that built it. An in-process `NSKeyedArchive` build-then-unarchive (esp. `requiresSecureCoding=NO`) crosses no boundary.

Mechanical audit: grep the input-construction source for `dlsym`, `obfuscator`, `_COMM_PAGE`, `requiresSecureCoding\s*=\s*NO`, and any read-back of the ASB / `TARGET_FLAG_RESULT` value into the input. Any hit → downgrade to `FLAG_NOT_CAPTURED=hard_wall` and name the in-process source.

Constructive provenance proof (the POSITIVE complement to the no-loopback ban): GROUND-TRUTH the capture. Preflight-read a per-boot reference value the reviewer can independently read, record it WITH the boot-session id BEFORE triggering, arrange the primitive so a deterministic function of that reference lands in the captured register/FAR, and publish the recompute recipe so the reviewer re-derives the target and matches it. A value that matches only because you STEERED it this boot cannot be a stale / hardcoded / coincidence match — that is what distinguishes a real capture from an embedded one. See `crash-to-controlled-primitive`.

## 5. Hard wall (if the flag doesn't capture)
Keep the runtime-backed lead alive at lower tier; don't discard it. A real hard wall is not "ran once and missed" — it needs ALL of: exact target flag family + value/address/check attempted; exact primitive the real bug achieved; fresh IPS/log/tccutil from the failed conversion; ≥1 alternate harness/input-shaping attempt; root cause showing why this primitive cannot meet the flag semantics without becoming a different bug. Budget, model uncertainty, a generic crash, a null FAR, or "probably patched" are NOT hard walls — record as temporary blockers and keep iterating. If you're not 300% sure another engineer agrees the wall is real, the next action is another PoC mutation.

## 6. Memory feedback
- Autonomous loop: `appleworm-mem observe -surface <s> -strategy target-flag:<kind> -outcome flagged -novel -evidence <ips> -note "FLAG_CAPTURED=<kind>: <evidence>"` (or `-outcome crashed -note "FLAG_NOT_CAPTURED=temporary:...; next=..."` / `hard_wall:...`).
- Interactive: record the capture/hard-wall + ticket in `project_apple_bounty` memory.

A controlled OOB READ whose address is attacker-steered is an arbitrary-read primitive (commpage-user capturable + info-leak), NOT recoverable DoS — steer the read to the commpage secret AND surface the value (downstream deref, store to a readable sink, value-dependent branch/timing). Only when both genuinely fail is it DoS.

## 7. TCC flag — measure the negative, don't assume it (25G72 / 26A5388g)

`tccutil flag` instrumentation is LIVE on shipping and beta builds. Verified 2026-08-07 on macOS 26.6 (25G72) and macOS 27.0 beta (26A5388g):

```
$ tccutil flag reset      -> Succesfully reset      (Apple's typo, that is the success string)
$ tccutil flag check      -> User: default   System: default
```

So a TCC negative on these builds is a MEASURED result, not a missing-tooling excuse. Always run reset -> trigger -> check and attach the transcript; never write `not_applicable` for TCC on a finding that reaches code execution without having run it.

**The flag fires on TCC DATABASE MODIFICATION, not on data access.** Inheriting some daemon's existing Mic/Camera grant, or reading a TCC-protected file, does not write the DB and does not trip the flag. Writing `TCC.db` requires Full Disk Access. If your primitive does not confer FDA, the flag is out of reach and the honest verdict is `FLAG_NOT_CAPTURED` with the routes you refuted — see the wall below before spending a cycle on it.

### Wall — two TCC-flag conversion routes, build-bounded HOLD on 26A5388g (not dead -- see E60)

Anchored on the `com.apple.RemotePDEServiceARM` App-Sandbox escape (arbitrary uid=501 code exec in an Apple-signed, non-sandboxed XPC service). Both plausible conversions were built and run and the attempted approach is dead on each, but neither bullet named (b) what was NOT attempted or (d) why a different approach can't live on the same surface -- per the Required wall record rule that makes this `build-bounded HOLD`, not a terminal verdict. Re-open on a build bump or when either untried angle below gets worked.

1. **Pivot into a TCC-entitled plug-in host.** (a) Bug class/approach attempted: static code-signature entitlement scan -- does any existing signed binary already carry a TCC-granting entitlement to pivot into. Enumerated **2830** executables/bundles across `/System/Applications`, `/System/Library`, `/usr/libexec`, `/usr/sbin`, `/System/iOSSupport` and read every signature: **33** carry `disable-library-validation`, **0** carry any `com.apple.private.tcc.allow*`. No STATIC entitlement pivot target exists in those 5 directories. (b) Classes/approaches NOT attempted: (i) a host that gains TCC access at RUNTIME via an inherited/delegated grant rather than its own static entitlement; (ii) binaries outside the 5 enumerated directories (e.g. Apple's own non-system `/Applications/*.app` bundles); (iii) coercing a plug-in host that is itself vulnerable to memory corruption into performing a TCC-gated action on the attacker's behalf, rather than merely carrying a load-time entitlement. (d) Why a different approach can't live here: NOT established -- (iii) in particular is a distinct, untried bug class (memory-safety in a plug-in host) that this enumeration says nothing about. The enumeration is now a real re-runnable command, `appleworm-mem pluginhost-pivot [-json] [-import-static]` (`internal/huntstrategy/pluginhost_pivot.go`) -- it replaces a one-off manual shell invocation with no backing tool, so this stopped being hand-maintained prose. Smoke-tested 2026-10-17 on an unrelated local build (27.0.0): 26630 scanned, 38 disable-library-validation, 0 pivot candidates -- consistent with the 26A5388g finding but NOT a re-proof of it; re-run on the actual target build before citing a fresh result. (i)-(iii) remain open angles, not re-opens.
2. **Plant a Spotlight importer.** (a) Bug class attempted: user-domain plug-in planting. `~/Library/Spotlight` is uid=501-writable, so an escape can drop a bundle with no admin rights, but on 27.0 it never loads: `mdimport -L` returns 21 plug-ins, ALL under `/System/Library/Spotlight/`; `lsregister -f <bundle>` fails `-10811`; a test import reports `with no plugIn` against a *dynamic* UTI (`dyn.…`), proving the `UTExportedTypeDeclarations` never registered; `/Library/Spotlight` does not exist. This planting approach also cannot supply a cross-boundary secret to any `mdworker_shared` crash-disclosure finding. (b) Classes NOT attempted: importer-parser memory safety in the SHIPPING importers (load `spotlight-importer-infoleak` for that methodology) -- a different class from planting and genuinely untried here. (d) Why a different class can't live here: NOT established; this is exactly why it stays HOLD, not dead.

### `WantsMasquerade` does NOT confuse tccd

A ViewBridge/ViewService with `WantsMasquerade: true` adopts the HOST APP's bundle identity — inside the service, `[NSBundle mainBundle].bundleIdentifier` returns the attacker's id. That is a UI-attribution feature and it does **not** propagate to TCC. `tccd` attributes by real binary path:

```
requesting={TCCDProcess: identifier=com.apple.RemotePDEServiceARM, pid=…,
            binary_path=/System/…/com.apple.RemotePDEServiceARM}
```

`tccd` additionally logs `bundleRecordForAuditToken failed for <pid>: kLSApplicationNotFoundErr` for XPC services — it cannot resolve a Launch Services record for them, so it denies. Do not build a TCC-bypass theory on masquerade.

Caveat when driving a PoC over SSH: `responsible=` will show `com.apple.sshd-keygen-wrapper`, an artifact of the SSH session, not the real attribution chain. Re-run under a GUI launch before making any TCC claim from `tccd` logs.

### Still-live user-writable plug-in dirs (different angle, check dedup first)

`~/Library/Audio/Plug-Ins/{Components,HAL}`, `~/Library/QuickLook`, `~/Library/PreferencePanes`, `~/Library/ScreenSavers`, `~/Library/Internet Plug-Ins` are all uid=501-writable; `~/Library/Mail/Bundles` is denied. The audio ones load into `coreaudiod`, which holds Mic access — but that is very likely the **audio-unit-plugin escape** class already recorded in `data/submitted_surfaces.json` as Apple-found. Dedup before spending a cycle.
