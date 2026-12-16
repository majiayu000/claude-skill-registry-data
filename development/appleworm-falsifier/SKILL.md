---
name: appleworm-falsifier
description: Load before leasing a high-priority lead or running expensive verification when no Gate-0 artifact exists yet; run an adversarial disproof pass and emit a typed falsifier verdict.
phase: hypothesis-validation
prerequisites: feedback-loop-optimizer, appleworm-pass-provenance
chains_with: feedback-loop-optimizer, apple-verify-gates, apple-red-team
gate_artifacts: falsifier_verdict
default_oracle: source/disasm/ledger check
validator_roles: disprover, hold-gate
negative_policy_traps: model-self-verification, vague-stop-rule, static-reach-as-reach
---

# APPLEWORM Falsifier

This skill is an **adversarial pre-verification filter**. It tries to kill a lead *before* the loop spends VM/device time on it. It is read-only: it inspects source, disasm, and typed ledgers; it does not run target code.

The falsifier is the mirror of `apple-red-team`. `apple-red-team` attacks a finding that already has a Gate-0 artifact; the falsifier attacks a hypothesis that does not.

## When to load

- A lead has `priority >= 80` and no confirmed Gate-0 artifact.
- The hunter is about to lease a lead for `verify-vm`, hardware run, Target Flag conversion, or other expensive work.
- The lead packet exists but the only evidence so far is model reasoning or static reach.

## Invariants

- The falsifier may only **disprove** or **hold**. It never confirms a finding as verified.
- A disproved lead must be recorded as a `killed-fp` observation or a falsifier `disproved-*` verdict.
- A lead that survives falsification gets an `admit-verification` verdict; Gate 0 still requires a real runtime artifact later.
- The falsifier is **not** a substitute for `apple-verify-gates` or `apple-red-team`.

## Procedure

1. **Read the lead packet** (`APPLEWORM_REVIEW_LANE` or equivalent):
   - boundary, victim, entrypoint, attacker input path
   - source/disasm anchor
   - bug class and trusted field
   - expected Gate-0 artifact

2. **Check the false-positive ledger**:
   - Grep `data/learning/false_positives.jsonl` for `location`, `primitive`, or `component_class` on the current build.
   - If a matching KILLED-FP row exists, emit `disproved-guard` or the matching typed class and stop.

3. **Attempt disproof in priority order**:
   - **Guard present**: find the validator/bounds check that cross-checks the trusted field. If the check exists and is reachable before the sink, emit `disproved-guard`.
   - **Path unreachable**: show that the claimed execution path cannot be reached from the entrypoint at runtime. Static call-graph reference is not enough. If unreachable, emit `disproved-unreachable`.
   - **Self-boundary**: show that the claimed victim is the same process/uid as the attacker, or that the harness constructs the vulnerable context itself. Emit `disproved-self-boundary`.
   - **By-design**: show the behavior is intentional, configuration-dependent, or not a security boundary in Apple software. Emit `disproved-by-design`.
   - **Missing capability**: show the attack requires an entitlement, platform binary, or other capability the attacker does not have. Emit `disproved-missing-capability`.

4. **If none of the above apply but evidence is insufficient**, emit `hold-insufficient-evidence` and name the exact missing proof.

5. **Record the verdict**:

   ```sh
   ./bin/appleworm-mem falsifier record -lead <slug> -build <B> -verdict <verdict> -reason "<one-line disproof>" [-backend <name>]
   ```

   If the verdict is a disproof, also write:

   ```sh
   ./bin/appleworm-mem observe -lead <slug> -surface <s> -outcome killed-fp -artifact "<pattern>" -disproof "<reason>" -disproof-class <class> -build <B>
   ```

## Verdict vocabulary

| Verdict | Meaning | Next action |
|---|---|---|
| `admit-verification` | Falsifier could not disprove; proceed to expensive verification. | Lease and run verify-vm/hardware/target-flag. |
| `disproved-guard` | A guard/validator blocks the claimed path. | Kill or pivot to a different field/boundary. |
| `disproved-unreachable` | The path is not reachable at runtime. | Revisit entrypoint or boundary; do not retry the same path. |
| `disproved-self-boundary` | The effect is inside the attacker's own process/context. | Build a real distinct-victim path before any ready claim. |
| `disproved-by-design` | The behavior is intentional, not a vulnerability. | Kill. |
| `disproved-missing-capability` | The attack requires a capability the attacker lacks. | Kill unless a path to obtain the capability is proven. |
| `hold-insufficient-evidence` | Not disproved, but the lead packet is missing a required proof. | Enrich the packet before leasing. |

## Integration with the runner

In `runner/hunt-claude.mjs` `nextYieldQueueItem()`, after the existing cooldown gate and before the lease, the runner checks:

```js
if (Number(item.priority || 0) >= 80 && !item.gate0_artifact && !falsifierAdmits(leadKey, item.build)) {
  console.log(`[falsifier-gate] skip lead=${leadKey}; no falsifier admission`);
  scheduleFalsifierReview(leadKey, item);
  continue;
}
```

`falsifierAdmits` calls `./bin/appleworm-mem falsifier check -lead K -build B`. If no admission exists, `scheduleFalsifierReview` enqueues a read-only falsifier task without leasing the lead.

## Stop rule

A falsifier pass ends when it either:
- emits a typed verdict and records it, or
- exhausts the five disproof angles and emits `hold-insufficient-evidence` with the exact missing proof.

"Model confidence" is not a stop rule.

## Evidence anchor

This skill is grounded in the APPLEWORM KILLED-FP discipline and the external VulnHunter observation that an independent falsification pass can eliminate ~55% of candidate findings before verification. Its concrete anchor is the existing `data/learning/false_positives.jsonl` ledger and the Gate-0 boundary rule in `CLAUDE.md`.
