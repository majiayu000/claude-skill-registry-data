---
name: crash-to-controlled-primitive
description: Use when a finding is crash-only, null-FAR, MTE tag-fault, parser crash, service crash, or memory-safety lead before deciding DoS/NEG. Forces instruction decode, input-control proof, non-MTE reproduction when needed, and conversion attempts.
---

# Crash To Controlled Primitive

Use before classifying any crash as DoS, exploitable, or dead.

## 0. Worth-a-week triage (apply in ORDER; each step can lower the ceiling or end it)
1. Real fault or deliberate stop? `panic("...")` with file:line, a watchdog, or an assertion = DoS ceiling — record the invariant and stop (NEG unless it bypasses a boundary). Only a "Kernel data abort" / EXC_BAD_ACCESS on attacker state continues.
2. Fault-address class (see §1 FAR CLASS): tiny/null = almost always dead; page-aligned = real OOB/UAF; attacker-scaled = steerable, strongest.
3. Read or write (decode the instruction, §1)? Grade a READ as disclosure-only until you can SHOW the write — "attacker data appears here" ≠ "attacker controls the pointer here".
4. Influence: do attacker-looking fills live in the registers/faulting address? Ignore tiny register values (a `0x1` is a count, not your data).
5. Which zone/object, and how far past.
A "deliberate stop" on step 1, or null-class on step 2 with no one-sentence upgrade mechanism, is record-and-move — not a week.

## 1. Decode The Crash
Record:
- `procName` and whether it is distinct victim or harness
- faulting image/function/offset
- instruction class: read, write, branch/call, PAC/auth, abort, null deref
- FAR/registers and whether FAR is mapped/non-zero
- FAR CLASS (the objective ceiling read): tiny/NULL (< 0x1000, e.g. `0x28` = base 0 + field offset) = null-class, almost always dead — you can't map the zero page so no groom lands, and a UAF faulting tiny is a null-out deref in a UAF's clothes; page-aligned (low 12 bits zero) = a real OOB/UAF at a chunk boundary; attacker-scaled (low bits encode `index*elem`, ≤2 distinct nibbles, e.g. `0x…4169` = your `0x41` fill + a field offset) = a STEERABLE unchecked index, the strongest. "Controlled" means you can MOVE the fault by changing input (`0x414141414169`), not that attacker bytes merely appear (`0x28`). A null-class fault upgrades only if you can name the exact mechanism in one sentence.
- OS build, SIP state, default runtime

> Silent heap OOB (no fault at the store, common on the non-MTE M2)? Re-run the lab under `libgmalloc` (`DYLD_INSERT_LIBRARIES=/usr/lib/libgmalloc.dylib`) or `MallocStackLogging`+`malloc_history` to force a precise guard-page fault AT the overflowing store and recover the victim chunk's alloc backtrace + `malloc_size`. LAB localization ONLY — never the shipped artifact (that runner is a §3 NEG *as evidence*; in the lab it is a triage tool).

## 2. Prove Input Control
Vary one structured field at a time:
- size/count/index/path/selector/pointer-like bytes
- preserve container validity
- show fault address/value/register changes with attacker field
- exclude OOM, assertion-only, and attacker-loopback explanations

## 3. Convert
Try at least:
- adjacent object or allocation-size shaping
- read target with secret bytes attacker cannot supply
- write target with readback or visible state change
- GROUND-TRUTH the control (beats capturing `0x41414141`, which anyone can put anywhere): preflight-read a PER-BOOT kernel value a reviewer can independently read, record it WITH the boot-session id BEFORE you trigger (unrecoverable after); arrange the bug so a deterministic function of that value and your input lands in the faulting register/address; trigger, read FAR; publish the recompute recipe (e.g. `TARGET = ((REF & 0xFFFFFFFF) + 0x10000) & 0xFFFFFFFF`) so the reviewer re-derives the target and matches it against FAR. The per-boot nature kills the stale/hardcoded/coincidence objection; state the field mask honestly (which bits you actually control).
- alternate delivery path into a distinct victim
- non-MTE M2 run for MTE/tag-fault artifacts

## 4. Hard Wall
A dead/NEG note needs: decoded instruction, control experiment, two alternate shapers or delivery paths, fresh IPS/log, and root cause. Same-process library crash is root-cause only unless reproduced in a real consumer across a boundary.
