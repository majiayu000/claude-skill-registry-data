---
name: target-flag-harness-factory
description: Use when a lead reaches register control, arbitrary read/write, TCC.db mutation, browser sandbox escape, kernel primitive, or any Apple Target Flag-applicable primitive.
---

# Target Flag Harness Factory

Goal: convert a real primitive into an Apple Target Flag capture or a 300%-sure hard wall before packaging.

## 1. Classify

Pick the flag family before writing harness code:

- kernel: kernel R/W, task-port, IOKit, PAC/control-flow, kernel state readback
- browser: Safari/WebContent sandbox escape, broker/GPU/UIProcess flag route
- tcc: primitive mutates real user/system TCC.db authorization state
- remote/userspace: 0-click or proximity victim produces controlled primitive

Run `./bin/appleworm-mem yield-plan flags -text "<primitive summary>"` and load `apple-target-flags`.

## 2. Valid Capture Shape

Valid only when the vulnerable path produces the value after attacker input crosses the real boundary.

Required:

- exact primitive, target, flag family, target process, OS build, SIP state
- denied pre-state or protected-state baseline where applicable
- raw capture output plus command transcript
- full 64-bit match, no loopback bits, no commpage/direct read stand-in
- distinct victim for library/memory-safety primitives

## 3. Harness Recipe

Build harness around primitive, not around flag:

1. Write `BASELINE_DENIED.txt`: same caller context, same SIP/TCC/sandbox state, direct access denied or cannot reach protected target.
2. Write `PRIMITIVE_TRACE.txt`: exact trigger, victim process, input bytes/fields, fault/readback/writeback, and why attacker controls primitive.
3. Add smallest adapter steering primitive to flag-bearing object or security state. Do not add helper entitlements, debugger-only state, DYLD injection, fake contexts, or SIP-disabled setup.
4. Capture `FLAG_RUN.txt` as one transcript: OS build, SIP state, command line, denied baseline, trigger, raw flag/value, and post-state proof.
5. Re-run once after cleanup. Single lucky read, stale file, or loopback-shaped value is HOLD.

For kernel/task-port flags, prefer readback/writeback first: kernel bytes, task-port behavior, fake-port receive/send effect, or protected state mutation. For browser/TCC flags, prefer denied-baseline side effects: broker action, sandbox escape operation, TCC.db authorization change, or protected bytes surfaced by victim.

## 4. Invalid Shortcuts

Reject immediately:

- same-process fake context
- value read directly by PoC, dlsym, commpage helper, or self-written file
- synthetic TCC.db edit
- SIP-disabled capture used as final system-boundary proof
- helper entitlement or SRD shell is the only reason the path reaches Apple code

## 5. Hard Wall Format

If capture fails, write a useful wall, not a quit note:

`hard_wall:<primitive>; flag=<target>; failed=<conversion step>; alternate=<shaping tried>; root_cause=<why semantics impossible>`

Missing any field means keep mutating.
