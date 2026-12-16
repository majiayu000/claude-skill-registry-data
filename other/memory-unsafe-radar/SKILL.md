---
name: memory-unsafe-radar
description: Use when APPLEWORM needs an autonomous local macOS scan for boundary, trusted-field, and sink clusters without online LLM disassembly.
---

<!-- @inventory Memory unsafe radar|whole-system deterministic scanner|boundary+trusted-field+sink cluster|static-lead|memory-safety|privacy-state-adjacent|local-string-scan|dossier:memory-unsafe-radar -->

# Memory Unsafe Radar

This is a process skill. It turns cheap local evidence into queued static leads, then forces the normal Gate-0 conversion path. It is not a vulnerability proof source.

Evidence anchors:
- `AppleUSBHostBillboardDevice` missed class: a device-served descriptor count (`bNumberOfAlternateModes`) can outrun `bLength` and produce a kernel OOB read visible to userspace.
- `screensharingd` missed class: a pre-auth response parser can trust a length field and read beyond an allocation, but remains HOLD unless a fault or returned-byte side effect is proven.
- PT-2026-65187 / CVE-2026-43792: Safari/macOS authorization state management allowed sensitive data access before Safari/macOS Tahoe 26.6.
- PT-2026-65189 / CVE-2026-43796: Apple OS data-protection weakness allowed app access to sensitive user data before the 26.6 / 15.7.8 / 14.8.8 fixed releases.

## Invariant

A radar hit is only actionable when one local Apple victim/consumer has all three structured signals: a real boundary, a trusted attacker-influenced field, and a memory sink or sensitive-state sink. A hit is HOLD until RE identifies the exact leaf and a stock runtime artifact proves the primitive crossed the boundary.

## Derivation

Run the local scanner first:

```sh
./bin/appleworm-mem memunsafe-radar scan -import-static -out data/intel/memunsafe_radar_latest.json -limit 50 -json
```

The scanner reads bounded bytes from high-signal macOS roots and extracts printable string clusters. It does not call an online LLM and does not disassemble every binary. Default roots cover system frameworks, private frameworks, app bundles, XPC services, daemons, kexts, DriverKit, QuickLook, Spotlight, Safari/WebKit, and Cryptex app paths. Add explicit `-root` paths for staged dyld-cache extractions, N-1/N diff workdirs, or target bundles.

Accept a row only if the imported static lead has:
- `source=memunsafe-radar`
- `boundary_hypothesis`
- `pattern_kind`
- `trusted_field`
- `sink` or a Safari/privacy state sink
- `required_runtime_artifact`
- notes saying the exact leaf must be RE-confirmed before mutation

## Conversion

For each static lead, first run:

```sh
./bin/appleworm-mem static-lead promote -id <static-lead-id> -json
```

Then RE the named image and replace the string-cluster hypothesis with an exact leaf/function, caller path, trusted field offset when available, and concrete delivery path. Only after that may a generator or fuzzer run.

Mutation discipline:
- Mutate only the named length/count/index/type/state field.
- Preserve the surrounding sample grammar and length/checksum relationships.
- Record the leaf, field, offset, mutation strategy, and coverage target in project memory or the work log before a fuzz campaign starts.
- Reject blind, coverage-blind, random, or decoder-breaking campaigns.

## Gate-0 Verify

The required artifact is one of:
- crash/panic IPS faulting in the named leaf inside a distinct Apple victim process,
- dtrace/log line showing the privileged side executed the leaf on attacker-controlled bytes,
- observable side effect such as leaked non-attacker-supplied bytes or sensitive-data/state access the caller cannot otherwise obtain.

Same-process harness crashes, scanner-only rows, SIP-disabled-only captures, and fake object/context calls are HOLD.

## Known Walls

Do not package a radar hit when:
- the only evidence is path/string proximity,
- the vulnerable function is never identified,
- the harness is the crashing process,
- the alleged leak contains only attacker-supplied bytes,
- a Safari/privacy row lacks a real origin/session/caller-state differential,
- a memory row lacks a concrete trusted field feeding the sink.

If the scanner repeatedly finds the same dead shape, record the structured reason on the static lead instead of suppressing by title or prose similarity.

## The appleworm-mem Loop

Autonomous refresh is served by `yield-plan next -autonomous` as `memunsafe-radar-refresh` when `data/intel/memunsafe_radar_latest.json` is missing or older than the stale interval.

Record conversion attempts with provenance:

```sh
./bin/appleworm-mem feedback action \
  -lead <static-lead-id> \
  -action-type static-audit \
  -boundary "<real boundary>" \
  -target "<image:function>" \
  -input "pattern_kind=<kind> trusted_field=<field> sink=<sink>" \
  -cheap-filter "memunsafe-radar cluster plus RE leaf anchor" \
  -oracle "Gate-0 stock victim artifact" \
  -expected-artifact "<IPS/log/readback path>" \
  -stop-rule "distinct-victim Gate-0 artifact, structured blocker, or hard wall with exact failed conversion" \
  -provenance "source_rev=<git-or-sha>;target_build=<build>;input_sha256=<sha256-or-NONE>"
```
