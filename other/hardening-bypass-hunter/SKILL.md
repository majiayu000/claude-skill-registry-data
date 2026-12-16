---
name: hardening-bypass-hunter
description: Route Apple hardening bypass hunts by deriving the current-build protection, gate, protected asset, attacker boundary, and same-run gated-vs-ungated oracle for Lockdown Mode, SIP/rootless, MIE/PAC/MTE/kalloc_type, AMFI/Gatekeeper, and TCC before handing off to the specialist skill.
phase: threat-model, entrypoint-discovery, hypothesis-generation, hypothesis-validation
win_class: hardening-bypass
entrypoint_types: xpc, mach, quicklook, spotlight, browser, app-bundle, profile-mdm, iokit
prerequisites: appleworm_pass_provenance
chains_with: mie-bypass, sandbox-tcc-bypass, privileged-sink-gap, gatekeeper-complete-bypass, apple-target-flags, verify-on-target, beta-lockdown-differential
gate_artifacts: protection_map, gated_vs_ungated_matrix, runtime_artifact
target_flag_applicability: commpage-user, commpage-kernel, tcc, not_applicable
default_oracle: gated-vs-ungated-runtime-differential
validator_roles: protection-router, boundary-checker, gate0-checker
negative_policy_traps: static-only, same-process, sip-off-artifact, empty-result, duplicate-tcc-workflow
---

# Hardening Bypass Hunter

## 1. Invariant

**A hardening bypass exists only when attacker-controlled input crosses a real boundary and reaches a path that lacks, weakens, or misapplies a protection that a sibling path enforces. The proof is a same-run gated-vs-ungated runtime differential, not a string hit, public talk, entitlement diff, or same-process lab call.**

This skill is a router. It does not replace the specialist skills. It names the protection, gate, protected asset, attacker boundary, current-build state, expected artifact, and next skill before expensive harness work starts.

## 2. Derive, don't hardcode

Create one row per candidate:

```text
protection=<lockdown|sip|amfi|gatekeeper|mie|tcc|entitlement>
gate=<function|entitlement|sysctl|policy|launch-constraint>
protected_asset=<parser|path|permission|memory target|network/call/share feature>
attacker_object=<file|message|profile|archive|xpc request|memory primitive>
boundary=<caller -> Apple victim/helper>
gated_path=<blocks/denies/rejects>
ungated_candidate=<sibling path>
next_skill=<skill>
oracle=<exact runtime artifact>
```

Derive current-build state first:

- **Lockdown Mode**: enumerate `LockdownMode.framework`, `security.mac.lockdown_mode_state`, `LDMGlobalEnabled`, `WKLockdownModeEnabled`, WebKit CaptivePortal selection, Lockdown entitlements, Safari per-site state, and framework soft-links.
- **SIP/rootless/AMFI/Gatekeeper**: enumerate rootless paths, quarantine appliers/checkers, LaunchServices, syspolicyd, amfid, launch constraints, entitlement gates, installer/update/profile helpers, and root-owned mutable state.
- **MIE/PAC/MTE/kalloc_type/CFI**: enumerate memory-corruption leads that stalled at a mitigation and look for signing-gadget, CFI-gap, tag-confusion, type-collision, non-MTE differential, or data-only target path.
- **TCC/privacy**: enumerate TCC side channels and TCC.db writers through `sandbox-tcc-bypass`. Keep read leaks separate from TCC Target Flag mutation.
- **Entitlement/policy gates**: enumerate XPC/Mach helpers where one method checks a gate and a sibling reaches the same sink without it.

## 3. Gated-vs-ungated differential

The differential is the hunt. In one run, prove both sides:

- **Gated path**: the protection blocks the same class of input on this build.
- **Ungated sibling**: attacker-controlled input reaches another Apple victim/helper and produces the effect anyway.

If you cannot name the blocked control and sibling effect for the same attacker object, the lead is HOLD.

## 4. Cheap filters before harness work

- Lockdown: verify real Lockdown state or mark the simulation gap.
- SIP/rootless/Gatekeeper: run on a SIP-on target or `verify-vm -sip-on`; SIP-off captures are root-cause artifacts only.
- MIE: tag faults and PAC/CFI aborts are not bypasses; route successful alternate paths to `mie-bypass`.
- TCC read side channels: require populated non-attacker data plus direct denied baseline in the same sandboxed run.
- TCC mutation: run `tccutil flag reset`, trigger the real primitive, then `tccutil flag check`.
- Deputy helpers: check launch constraints before building a harness.
- External research: talks/slides/writeups live under `data/learning/external-talks/` and can only seed strategy.

## 5. Specialist handoff

- `mie-bypass`: PAC, CFI, MTE, kalloc_type, cast-guard, and non-MTE differential work.
- `sandbox-tcc-bypass`: App Sandbox/TCC read side channels and TCC.db mutation candidates.
- `apple-target-flags`: register control, arbitrary read/write, code exec, or TCC.db mutation.
- `privileged-sink-gap`: missing gate on a sibling path into a privileged sink, including Lockdown parser or entitlement gaps.
- `gatekeeper-complete-bypass`: quarantine, notarization, translocation, LaunchServices, and Safari-downloaded app flows.
- `verify-on-target` / `tart-vm-isolation`: SIP-dependent and panic-class verification.
- `beta-lockdown-differential`: multiplier evidence after a base bug already has Gate-0 proof.

Do not fork an existing TCC, Target Flag, Gatekeeper, or MIE procedure. Route into it and record the routing row.

## 6. Gate-0 verify

Acceptable artifacts: distinct Apple victim crash/panic/log, protected data/readback or state mutation, Target Flag capture that passes `apple-target-flags`, or a control+attack transcript showing the protection blocks the control path while the sibling path succeeds.

Rejected artifacts: external research corpus files, string hits, entitlement diffs, disassembly-only reach, same-process library calls, fake contexts, SIP-disabled-only success for SIP/rootless/AMFI/Gatekeeper, and empty TCC/Spotlight/IDS/StatusKit rows.

## 7. Known walls

- TCC read-only side channels are not TCC Target Flags.
- Published Lockdown target lists from older builds are stale until re-derived.
- Per-site Lockdown opt-outs in Safari are expected user policy unless the attacker sets or bypasses them without consent.
- A mitigation firing is not a mitigation bypass.
- Bypass of a protection with no user-security effect is not payout impact.

## 8. appleworm-mem loop

```bash
./bin/appleworm-mem observe -lead <slug> \
  -surface hardening-bypass:<protection> \
  -strategy gated-vs-ungated-differential \
  -outcome <leaked|flagged|crashed|hold> \
  -evidence <artifact-path-or-NONE> \
  -note "gate=<gate>; gated_path=<blocked>; ungated_path=<effect>; next_skill=<skill>; target_flag=<kind|not_applicable>"
```

## Evidence anchors

- Lockdown PDF/font parser bypass shape in `skills/privileged-sink-gap/SKILL.md`.
- SIP/rootless launch-constraint false-positive in `skills/sandbox-tcc-bypass/SKILL.md` and `skills/known-walls/SKILL.md`.
- MIE/PAC/MTE oracles in `skills/mie-bypass/SKILL.md`.
- TCC flag/read split in `skills/apple-target-flags/SKILL.md` and `skills/sandbox-tcc-bypass/SKILL.md`.
