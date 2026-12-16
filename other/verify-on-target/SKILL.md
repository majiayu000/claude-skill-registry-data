---
name: verify-on-target
description: Use to RUN a candidate PoC on the real SIP-on target and judge it honestly with the Gate-0 runtime-artifact rule, then write the outcome back to memory so the hunt compounds. Counters the base model's habit of claiming a finding from static reasoning alone.
---

# Verify on target — runtime truth, then remember

A return code is not proof. Only a real runtime artifact counts. This skill is the moat: it is what keeps findings real and what feeds the memory.
If the evidence or prompt context is truncated, do not fill in missing detail from memory. Re-read the exact source or artifact slice first.

## Run
- Execute the PoC on the real target via the verify tool with signal-truth detection: a memory-safety crash = the child exits on SIGSEGV/SIGBUS/SIGABRT, or a fresh crash .ips lands. Force full decode/parse — never a lazy/deferred path.
- **SIP-dependent finding** (Gatekeeper / exec-policy / AMFI / notarization / SIP-gated kernel-fs): the M2 host is permanently SIP-off, so run it in the SIP-on base — `appleworm-mem verify-vm -sip-on -run <poc>` (clones the configured SIP-on base from `config/lab-resources.yaml`: SIP + Gatekeeper assessments + Authenticated-Root all ON). On a crash in a guest whose own `csrutil` reports enabled, verify-vm records `SIP-ON VERIFIED base=<configured-sip-on-base> csrutil=enabled`; carry that token into the finding's `observe -note` / `-evidence` to lift the §2b hold (see apple-verify-gates §2b). Needs the EXACT 25F84 build or a real GUI Aqua session (Finder/LaunchServices)? Use the interactive local Mac instead.
- If the candidate demonstrates register control, arbitrary read/write, code execution, or TCC database modification, switch to `apple-target-flags` before declaring success. Generic crashes are not enough when Apple's Target Flags apply; keep pushing the PoC until `FLAG_CAPTURED` or a root-caused hard wall.
- Keep `.ips`, logs, and inline side-effect captures as first-class evidence. If the lead still pays at a lower tier, keep it alive rather than throwing it away because the flag path is not immediate.

## Judge — Gate-0 (reject by default)
- **Harness procName / fake object = no boundary.** If the IPS `procName` is the harness, or the PoC constructs/fakes the vulnerable object/context and calls the Apple library leaf itself, record HOLD/NEG self-corruption. It is not verified until a distinct Apple victim/consumer receives attacker input across a delivery or privilege boundary and the artifact fires there. OE90000000000020 was closed into OE9000000000016 for exactly this miss.
- **FLAG_CAPTURED** (`flagged`) beats a generic crash/readback: preserve the IPS or `tccutil flag check` log and route the lead to submission packaging.
- **FLAG_NOT_CAPTURED** is not failure if a real primitive fired, but it is a blocker for max-tier readiness. Treat it as temporary unless the note contains `hard_wall:` with exact primitive, target flag, failed conversion step, alternate shaping tried, and root cause. Keep the generic artifact, record the blocker, and continue flag conversion. After a real hard wall, preserve the generic runtime artifact as a possible lower-tier submission instead of discarding the finding.
- **FAR = 0** → NULL-deref → DoS, not a finding. NEG.
- **Recoverable DoS**, clean restart, no security boundary crossed → out of scope. NEG.
- **Defensive kernel panic only** → NEG. If the panic is a deliberate/self-protective kernel assertion, guard, watchdog, bounds check, or fail-stop and you are 400% sure there is no memory corruption, no attacker-controlled read/write/register state, no privilege gain, no persistence, no data loss, and no security-mechanism degradation beyond the panic itself, it is not a finding. Record the wall and stop trying to package it.
- **Controlled write** requires FAR in a mapped heap chunk AND the stored value attacker-derived (cross-ref the input bytes), not a constant/zero.
- **Static reach ≠ reach**: if you only have a Ghidra call-graph and no panic/log/dtrace from the privileged side, it is a HOLD, not a finding.
- Caller trace 2 frames up for any memory-safety claim; any caller defense (bzero/length-gate/spec check) kills it.
- If the report text was clipped, fetch the exact evidence path again before making a dead-vs-HOLD call.

## Always write back to memory (this is what makes the hunt learn)
- `appleworm-mem observe -surface <s> -strategy <x> -class <c> -method <m> -location <binary:function[@offset]> -outcome <flagged|crashed|leaked|parsed|rejected> [-novel]`  (novel = the FIRST flag/crash/leak on this surface). **Leaf granularity is mandatory** for a leaf audit: `-location` MUST be the concrete `binary:function` (+`@offset` when known), never a vague slug — that is what lets a future cycle see THIS leaf was checked instead of re-walking it ("checked for what" becomes queryable).
- On a bounded/`rejected` outcome, ALSO pass `-note "<the exact gate that killed it: caller bzeros + cmp len before copy / umulh overflow guard / length-gate>"` — the WHY is the half of coverage that prose-only memories left un-queryable.
- On Target Flag capture: `appleworm-mem observe -surface <s> -strategy target-flag:<kind> -outcome flagged -novel -evidence <ips-or-log> -note "FLAG_CAPTURED=<kind>: <why the artifact proves it>"`.
- On failed flag conversion: use `FLAG_NOT_CAPTURED=temporary:<failed conversion>; next=<specific mutation>` and keep iterating. Use `FLAG_NOT_CAPTURED=hard_wall:...` only when the blocker is proven enough that continuing would require a different bug or violate host safety/Apple rules.
- On a real crash: `appleworm-mem promote -format <f> -file <crasher>` so future batches mutate from it.
- Record the lesson: `appleworm-mem learn -surface <s> -claim "<reusable heuristic>" [-validated -reward 5]`. Mark `-validated` ONLY when a runtime artifact backed the claim.
