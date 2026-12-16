---
name: pac-dataonly-escalation
description: Use after arm64e/PAC-adjacent memory corruption, R/W, PC control, authenticated-pointer crash, or control-flow claim. Forces concrete PAC context mapping, authenticated-use proof, data-only target search, and Target Flag escalation before claiming code execution or folding.
---

# PAC / Data-Only Escalation

Use when a primitive reaches R/W, PC control, PAC failure, callback corruption, JOP idea, or arm64e victim state. Raw R/W is a milestone, not a code-exec claim.

## 1. Classify Pointer Context
- list the exact corrupted pointer/value, storage object, image, function, and victim process
- identify whether the use is signed, unsigned, data-only, or never consumed
- record likely key/discriminator context only if observed in disassembly/runtime state
- keep PAC-failure crashes as blocked-path evidence, not success

## 2. PAC Triage Recipe

Before claiming control-flow:

1. Disassemble the use site and note exact PAC instruction family (`aut*`, `pac*`, `blr*`, `bra*`, `ret*`) plus key/discriminator only when visible from code or runtime state.
2. Record whether attacker controls pointer bytes, adjacent discriminator/context bytes, allocation timing, and first authenticated use.
3. If authenticated branch fails, keep the IPS/log as blocked-path evidence and pivot to unsigned consumers of the same corrupted object.
4. If authenticated call target works, prove it in victim with a unique marker effect, not just non-crash.
5. If MTE/MIE host turns the path into tag-fault noise, reproduce the controlled write/read/use on the non-MTE M2 before final claim.

## 3. Prefer Data-Only Security State First
Look for unsigned authorization decisions before control-flow:
- entitlement/auth/cache booleans
- sandbox/TCC policy result objects
- XPC reply values, audit-token-derived state, file descriptors
- path, UID, PID, token, or ACL objects later trusted by a privileged component

## 4. Prove In Victim
Required artifact shape:
`primitive -> corrupted field -> authenticated/data-only use -> observable effect`.

Acceptable effects:
- controlled authenticated call target in the real victim
- data-only authorization/state change the caller cannot otherwise cause
- Target Flag capture produced by the vulnerable path
- denied-baseline plus protected read/write/action

## 5. Hard Wall
Do not mark PAC blocked until you have:
- PAC-failure IPS/log for the attempted control-flow path
- one alternate authenticated use tried
- one data-only target tried
- reason the primitive cannot reach flag-bearing/security state without a different bug

## 6. The loop

Record each result: `${MEM} observe -surface pac:<victim> -strategy <authenticated|data-only> -outcome <crashed|flagged|hold|rejected> -note "<pointer context + use site + observable effect>"`. On a PAC wall (only after the §5 checklist): `${MEM} learn -surface pac:<victim> -claim "<key/discriminator context + why control-flow is blocked + data-only target tried>"`.
