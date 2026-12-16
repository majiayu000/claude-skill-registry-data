---
name: appleworm-pass-provenance
description: Use at APPLEWORM hunt/self-improvement pass start, and before trusting cross-pass evidence, source diffs, duplicate suppression, stale negative verdicts, generated repros, or package readiness. Pins source/build/artifact provenance so stale evidence becomes HOLD/retry, not a finding or a wall.
---

# APPLEWORM Pass Provenance

This is a process skill. It adapts the useful Mantis lessons to APPLEWORM without weakening Gate 0: immutable pass identity, explicit inter-stage contracts, no host-running untrusted repro code, stale-evidence guards, conservative dedupe, calibration from evidence, and reflection into structured memory.

Evidence anchors: Mantis describes a modular security-review pipeline with snapshot-per-pass support, inter-stage state contracts, reproduction in isolation, calibration, and reflection. APPLEWORM local anchors are the Gate-0 static-only rejection history, fabricated Target Flag captures, and self-boundary Apple-library failures recorded in `CLAUDE.md`.

## Invariant

Every verdict must name the exact source bytes, target build, delivery boundary, and artifact bytes it came from. If any provenance field is missing, mismatched, or stale, the verdict is HOLD/retry-later until re-run on the current target; never promote it to package-ready, duplicate, false-positive, non-viable, or hard-wall.

## When To Load

- At the start of every hunt or self-improvement pass, immediately after `skills/feedback-loop-optimizer/SKILL.md`.
- Before trusting evidence from a previous cycle, old package, old build, source diff, staged dyld cache, IPSW, VM run, or generated reproducer.
- Before suppressing a lead as duplicate, terminal, non-viable, or already-covered.
- Before marking a package triage-ready or submit-ready.
- Before running generated code that might crash, panic, mutate state, open XPC/Mach services, touch profiles/TCC/quarantine, or talk to attached hardware.

## Pass Record

Keep a short pass record in the lead workspace notes, and mirror the same string into feedback records with `-provenance`:

```text
APPLEWORM_PASS_PROVENANCE
lead: <leased slug>
source_root: <repo, staged dyld cache, IPSW tree, or binary>
source_rev: <git sha, build-pair id, or sha256:...>
target_build: <sw_vers build / iOS build / VM base build>
boundary: <victim/delivery/privilege boundary>
victim: <real Apple process/service, or HOLD if lab-only>
input_sha256: <seed/payload hash, or NONE>
artifact_sha256: <IPS/log/readback/package hash, or PENDING>
mode: current|stale|halt
```

Use exact string equality for provenance. A commit prefix, "latest", branch name, macOS marketing version, or a prose description is not a stable identity. For dirty or generated inputs, hash the bytes:

```sh
git rev-parse HEAD
sw_vers -productVersion && sw_vers -buildVersion
shasum -a 256 <payload-or-evidence>
```

## HEAD Drift Is Not A Broken Command

`source_rev` pins the source bytes the evidence came from. It is NOT an assertion that the checkout will still be at that commit later. The overseer commits source/control-plane fixes CONCURRENTLY with hunt cycles by design, so `git rev-parse HEAD` legitimately advances between an action and its paired observation. Two live cycles read that drift as a broken command, wrote `outcome=invalid` / `failure_class=invalid-command`, and threw away the real work they had already done (a crash-corpus finding audit and a root-victim admission scan). Nothing about the target had changed.

When the observed rev differs from the recorded `source_rev`, decide with git, not with judgement:

```sh
git merge-base --is-ancestor <recorded_source_rev> <actual_source_rev>   # rc 0 = the pass only moved forward
git diff --quiet <recorded_source_rev> <actual_source_rev> -- <evidence-bearing paths>
```

- Recorded rev is an ANCESTOR and the evidence-bearing paths are unchanged: expected pass drift. Continue the action, re-run the oracle on the current checkout, and record the observation with `actual_source_rev` alongside `source_rev`. This is never `invalid-command`.
- Recorded rev is an ANCESTOR but an evidence-bearing path changed: `failure_class=stale-evidence`, `next-action=retry-later`, replay on the current rev.
- Recorded rev is NOT an ancestor (divergent branch, foreign checkout, unknown object): the evidence came from a different source tree. Treat it as `stale-evidence` and replay; only call it `invalid-command` when the command itself could not run.

Always carry BOTH revs in provenance when they differ, because that structured pair is what the ledger gate reads:

```text
-provenance "source_rev=<rev at action time>;actual_source_rev=<rev observed now>;target_build=<build>"
```

`./bin/appleworm-mem feedback observation` rejects `-failure-class invalid-command` when `source_rev` is a git ancestor of `actual_source_rev`; that rejection is the deterministic checker for this rule, not a suggestion.

## Feedback Ledger Contract

For each non-trivial action, add `-provenance` and an objective `-stop-rule` to the durable action. Repeat or inherit the same provenance on the paired observation.

```sh
./bin/appleworm-mem feedback action \
  -lead <slug> \
  -action-type verify \
  -boundary "<delivery/privilege boundary>" \
  -target "<binary:function/service/package>" \
  -input "<payload/command>" \
  -cheap-filter "<fast precheck>" \
  -oracle "<verify-gate|verify-vm|ips parser|package-lint|doctor>" \
  -expected-artifact "<IPS/log/readback/FLAG>" \
  -stop-rule "<exact artifact, retry, pivot, or hard-wall condition>" \
  -provenance "source_rev=<sha-or-buildpair>;target_build=<build>;input_sha256=<sha256-or-NONE>"
```

Observation rules:

- `failure_class=none` only when the oracle reached the intended boundary/sink on the named provenance.
- `failure_class=stale-evidence` when a prior artifact/source/build does not match the current pass and the claim needs replay.
- `failure_class=invalid-command` when compile, launch, observer, sandbox, signing, or missing-tool setup fails before the target sink is reached.
- `failure_class=transient-infra` with a typed `failure_subtype` when external lab state blocks a valid attempt: `tart-vm`, `gui-session`, `device-absent`, `companion-absent`, `session-absent`, `hardware-absent`, `signing-profile`, `producer-absent`, `prerequisite-missing`, `consumer-absent`, `external-admission`, or `host-policy`.
- `signing-profile` is inadmissible while `./bin/appleworm-mem admission-scan -kind signing-profile` reports `adhoc_app_sandbox_producer=1`: a local App-Sandbox producer is built ad-hoc (`codesign --sign -` plus `com.apple.security.app-sandbox`) and needs no Developer ID. Zero valid identities is not a lab-state blocker for that harness.
- `consumer-absent` / `session-absent` are equally inadmissible for a LOCAL App-Sandbox producer while the same probe reports `adhoc_app_sandbox_producer_launch=1`: that metric means LaunchServices already executed an ad-hoc sandboxed bundle on this host and minted its container, so a producer that does not run is `failure_class=invalid-command` (harness defect, repair against the recipe in `adhoc_app_sandbox_producer_launch_detail`), never `transient-infra` / `retry-later`.
- `failure_class=no-distinct-victim` or `self-boundary` when the lab harness fired but no real Apple victim consumed the input across a boundary.

## Stale-Evidence Guard

Stale evidence is not negative evidence.

- Do not mark `failed_to_reproduce`, `DUPLICATE`, `FALSE_POSITIVE`, `NON_VIABLE`, `verified`, package-ready, or hard-wall from evidence gathered on a different target build/source snapshot.
- Re-run the same payload or minimized equivalent on the current target. If the current lab resource is absent, record `transient-infra` and `retry-later`.
- If the source artifact advanced, re-check the exact code path under the current bytes before trusting old line numbers, function sizes, or reachability.
- If the old evidence was a valid Gate-0 artifact, keep it as a historical component; downgrade only after the current oracle reaches the same boundary and shows the primitive no longer fires.

## No Host-Run Rule For Generated Repros

Generated repro code is untrusted until read or constrained. APPLEWORM sometimes must use host macOS APIs, so the rule is not "Docker always"; it is "never bypass APPLEWORM isolation wrappers."

- Kernel, IOKit, DriverKit, USB/Thunderbolt/BT/NFC, or panic-class triggers: run only through `appleworm-mem verify-vm` or the specific hardware preflight lane. Never run them on the bare host.
- Userspace parser/lab harnesses: build in the lead workspace, run through `appleworm-mem verify-gate -- <cmd>` for target delivery, and keep lab crashes as HOLD/root-cause evidence until a distinct victim fires.
- Commands that can wait on UI, XPC, network, device state, or daemon callbacks need an outer wall-clock deadline and cleanup trap before the target trigger.
- If setup fails before the sink is reached, record `invalid-command` or `transient-infra`; do not learn anything about exploitability from that run.

## Same-Bug Predicate

Conservative dedupe protects standing. Suppress only when structured identity matches:

- same stable lead or submitted-surface key,
- same bug class / primitive class,
- same boundary/victim,
- same source build or artifact identity, and
- same root-cause location (`binary:function` / selector / syscall / package check), with line-only drift accounted for by a current source check.

Never suppress on title, prose summary, model similarity, basename, or shared function name alone. If the current snapshot differs and the same-bug predicate is incomplete, mark "possibly related" in notes and keep the lead open for replay or human audit.

## Calibration And Reflection

- Before packaging or downgrading, run the APPLEWORM calibration tools that match the artifact: `yield-plan score`, `yield-plan analyst`, package lint, Apple Target Flag audit, and the relevant `apple-*` verify/red-team skills.
- At pass end, write one durable lesson for each false assumption, tool failure, and successful strategy. Missing or empty logs are themselves a learning; record the telemetry gap instead of silently producing no learnings.
- Reflection writes must stay structured: use `appleworm-mem feedback observation`, `appleworm-mem learn`, or `appleworm-mem intervene`. Do not create a prose-only lesson when a typed field exists.

## Write It Back

Typical observation for stale cross-pass proof:

```sh
./bin/appleworm-mem feedback observation \
  -id <action-id> \
  -lead <slug> \
  -outcome hold \
  -oracle-result "prior IPS build/source does not match current target; replay required" \
  -artifact <old-evidence-or-NONE> \
  -failure-class stale-evidence \
  -next-action retry-later \
  -memory-write "./bin/appleworm-mem observe -lead <slug> -outcome hold -note 'stale evidence; replay on current build required'" \
  -provenance "source_rev=<old>;target_build=<old>;current_target_build=<current>"
```

Record self-improvements against this skill only when the oracle is external:

```sh
./bin/appleworm-mem intervene -tier skill -scope provenance -change "added/used appleworm-pass-provenance after stale evidence caused <exact blocked claim>; oracle=<test/package-lint/doctor/replay>"
```
