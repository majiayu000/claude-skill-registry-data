---
name: high-reward-recovery
description: Use when the APPLEWORM queue serves a high-reward-recovery lead (especially blocked-bounty). Converts cooled $500K+ research-intel / bounty rows into a concrete, surface-specific hunt rather than retreading the same no-progress blocker.
---

# High-reward recovery — unstick a cooled $500K+ bounty row

The queue has surfaced a cooled or no-progress high-reward lead. The goal is NOT to retry the same action that already failed. The goal is to change ONE variable that turns the abstract cue into a concrete, runnable hunt with a cheap filter and an external oracle.

## Pick exactly one lead

Use only the leads listed in the recovery row. Do not open a new surface. Pick the highest-EV lead whose blocker class you can concretely retire:

1. `research-intel-kext-userspace-harness-iokit-externalmethods` — most concrete; load `skills/iokit-userclient-reach/SKILL.md`.
2. `research-intel-kernel-primitive-conversion-target-flag-upgrade` — needs an existing crash/RW primitive to convert; check `work/variant-diff/leads/`, `data/learning/crash-audit/`, and recent IPS files for a kernel primitive candidate first.
3. `research-intel-pcc-request-data-boundary-reward-lane` — highest ceiling but remote-safe only; do NOT probe production PCC. Look for local serialization/policy code (PCC attestation stubs, request-data parsers, entitlement checks) and produce a local proof of concept.

## Materialize the lead in one cycle

Before touching any target, write a constrained feedback action:

```sh
./bin/appleworm-mem feedback action \
  -lead <chosen-lead> \
  -action-type <static-audit|harness-build|verify> \
  -boundary "<attacker->victim boundary from the cue>" \
  -target "<binary:function or service:selector>" \
  -input "<specific file/command/seed>" \
  -cheap-filter "<fast reachability test>" \
  -oracle "<external checker that decides success/failure>" \
  -expected-artifact "<path to IPS/log/readback/FLAG>" \
  -stop-rule "<when to package, pivot, or record hard-wall>"
```

Then run the cheap filter. If it passes, run the oracle. Immediately record the observation with the SAME action id:

```sh
./bin/appleworm-mem feedback observation \
  -id <action-id> \
  -lead <chosen-lead> \
  -outcome <invalid|parsed|crashed|flagged|leaked|wall> \
  -oracle-result "<one-line exact result>" \
  -artifact "<path-or-NONE>" \
  -failure-class <invalid-command|reachability-wall|legality-wall|no-distinct-victim|transient-infra|none> \
  -next-action <extend|modify|revoke|pivot|retry-later> \
  -memory-write "<exact appleworm-mem observe/learn/intervene command>"
```

## Surface-specific load order

Always load the surface skill named in the lead BEFORE acting:

- IOKit user clients → `skills/iokit-userclient-reach/SKILL.md`
- Kernel primitive conversion → `skills/crash-to-controlled-primitive/SKILL.md`, then `skills/kernel-groom-matrix/SKILL.md` if a primitive fires
- PCC / attestation → `skills/pcc-service-safety/SKILL.md`
- Sandbox/TCC → `skills/apple-target-flags/SKILL.md`
- Browser/WebKit → `skills/browser-sandbox-chain/SKILL.md`
- Wireless proximity → `skills/apple-red-team/SKILL.md` + `skills/attack-surface-map/SKILL.md`

If the lead has no obvious surface skill, run `./bin/appleworm-mem research-intel proof-note -id <cue-id>` and use the printed template to scope the first action.

## Blocker retirement rules

A blocker is only retired when you can write ONE of these to memory:

1. **Reach artifact**: the target selector/parser reaches the real handler body with attacker-controlled bytes (not a dispatch rejection). Path/log/IPS included.
2. **Hard-wall note** with all five fields: `primitive=<what you have>`, `target=<what you want>`, `failed_step=<exact command/oracle>`, `alternate_shaping=<what else you tried>`, `root_cause=<why no shaping can work>`.
3. **Transient-infra retry-later**: the failure is a known fleet issue (Tart clone contention, signing profile, missing GUI session). Release the lease and schedule retry; do NOT burn the lead as negative.

## What NOT to do

- Do not run broad static audits of the whole component.
- Do not retry the exact prior action without changing one variable (boundary, victim, input, oracle, or skill).
- Do not record a wall without the five hard-wall fields.
- Do not chase the highest ceiling (PCC) if a lower ceiling lead can be materialized faster today.

## Success signal

The recovery row is cleared when the chosen lead either:
- Produces a confirmed finding / HOLD with runtime artifact, OR
- Is marked `dead` via `research-intel mark -id <cue-id> -status dead -evidence <hard-wall-file>` with a complete hard-wall note, OR
- Is promoted to `needs-run` with a concrete workspace and next three actions.

If you clear one lead, move to the next listed lead in the same recovery row before declaring the row done.
