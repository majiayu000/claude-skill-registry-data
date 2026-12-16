---
name: mie-bypass
description: Hunt Apple Memory Integrity Enforcement bypasses — PAC, CFI, MTE, kalloc_type, and kernel/userland cast-guard gaps that let a constrained memory bug become a real read/write/exec primitive.
---

# MIE / MTE / PAC / CFI mitigation-bypass audit

## Invariant

Apple Memory Integrity Enforcement (MIE) is the umbrella of mitigations that turn many classic memory-corruption bugs into crashes: PAC (pointer authentication), CFI (control-flow integrity), MTE (memory tagging), kalloc_type (type-based allocation separation), and kernel/userland cast guards. A "MIE bypass" is any reachable path where an attacker-controlled memory bug bypasses one of these protections and produces a security-relevant primitive (arbitrary read/write, PC control, type confusion across isolation boundaries, or code execution) that would have been stopped if the mitigation had behaved as intended.

## Derive-don't-hardcode

On each new macOS/iOS build, audit these mitigation surfaces for the same bypass shape:

1. **PAC signing/verification gaps** — look for authenticated pointers that are signed with a known/constant context, re-signed by a gadget the attacker can reach, or compared against a value derived from attacker-controlled state. Targets: ObjC method caches, vtables, C++ vptrs, kernel `struct pointer`s, IOKit OSObject vtables, function pointers in shared caches.
2. **CFI indirect-branch gaps** — look for indirect calls/jumps that bypass the CFI bitmap because the target is fetched before the check, the check is elided in an error path, or the type hash is attacker-controlled. Targets: `__cfi_check` failures, `br xN` before validation, `libdispatch`/`xpc` callbacks.
3. **MTE tag reuse / tag confusion** — look for allocation sites that reuse tags without full zeroing, tag-check elisions in fast paths, or pointer-tag fields stored next to attacker data. Targets: heap groom paths, `vm_allocate`/`kalloc` tag assignment, `memmove` across differently tagged regions.
4. **kalloc_type type collision** — look for two distinct kernel types placed in the same kalloc_type bucket whose fields overlap usefully when one object is freed and another allocated at the same address. Targets: UAF-to-type-confusion in IOKit, XNU sockets, Mach ports, vouchers, IOSurface.
5. **Kernel/userland cast-guard skips** — look for `__ptrauth`, `__kptr`, or Swift runtime casts that trust a type token without verifying it, or that fail open when a validation function returns an ignored error.
6. **MTE-to-non-MTE differential** — a crash that is a non-exploitable tag fault on an MTE host may be a controlled write/exec primitive on the non-MTE M2. The non-MTE reproduction is the real exploitability oracle; the MTE crash is evidence the primitive exists.

The common bug shape: a **memory primitive reaches a mitigation check that is either absent, mis-applied, or can be forged/confused by the attacker**, allowing the primitive to affect a security-relevant object or control-flow target.

## Gated-vs-ungated differential

- **Intended/gated path**: the mitigation check fires and stops the attack (PAC mismatch -> crash, CFI abort, MTE tag fault, kalloc_type mismatch panic, cast-guard failure).
- **Vulnerable/ungated path**: the check is skipped, uses attacker-controlled state, or fails open, so the same primitive reaches a protected target.

## Trigger surface / reach

Local unprivileged process required for most paths; some PAC/CFI bugs may be reachable from sandboxed apps or via parser-triggered code paths. Kernel paths need a reachable syscall/IOKit selector/Mach trap. Userland paths need a reachable framework API or XPC endpoint.

MIE bypasses are NOT purely theoretical compiler bugs — the artifact must show a real Apple victim process or the kernel failing to enforce the mitigation against attacker input.

## Gate-0 Verify

The artifact must prove that a mitigation was bypassed and a security-relevant primitive was gained. Exact oracles:

- **PAC bypass**: an authenticated pointer is overwritten with an attacker-forged value and dereferenced successfully, or a controlled pointer survives a PAC check that should have rejected it. Capture faulting PC, target register, and PAC context bits.
- **CFI bypass**: an indirect branch lands at an attacker-chosen address outside the allowed target set. Capture the branch instruction, target address, and CFI bitmap/hash state.
- **MTE tag confusion**: a store/load to an attacker-chosen tag succeeds when it should fault, OR a tag fault reveals a controllable primitive. On non-MTE M2, show the same input corrupts an adjacent object and produces a controllable effect.
- **kalloc_type collision**: a UAF is replaced by a different-typed object and a field overlap gives read/write/free primitive. Capture allocation type IDs, free/realloc sequence, and field-level corruption effect.
- **Cast-guard skip**: a typed pointer is accepted as a different type and used for a privileged operation. Capture the confused type and the resulting effect.

For every surface the artifact must include:
1. The **mitigation that should have stopped** the primitive.
2. The **attacker-controlled input/state** that defeated it.
3. The **observable success** (controlled read/write/exec, PC control, Target Flag capture).
4. A **non-MTE M2 reproduction** where relevant, because MTE tag faults alone are not a submission.

## Known walls

- An MTE tag fault with no adjacent-object corruption on a non-MTE host is usually a **dead end** (tag-only DoS).
- PAC failures (`EXC_BAD_ACCESS (PAC)`) that cannot be reproduced as a forgery or signing-gadget chain are crashes, not bypasses.
- kalloc_type panics that are deterministic and not replaceable with a useful type are mitigations working as intended.
- CFI aborts that land in a valid but unexpected target may still be within policy; the bypass requires an **invalid** target chosen by the attacker.
- Headless/SIP-off hosts can still root-cause the primitive, but the final artifact needs stock SIP-on and, for MTE-specific claims, an MTE host.

## The appleworm-mem loop

Record a confirmed finding:

```bash
./bin/appleworm-mem observe -lead mie-bypass-<surface>-<build> \
  -surface <binary:function> \
  -strategy disasm-anchored-mitigation-audit \
  -outcome crashed \
  -evidence <ips-or-probe-log.txt> \
  -far 0x... \
  -note "PAC/CFI/MTE/kalloc_type/cast-guard bypass on <build>; mitigation <X> skipped/defeated; controlled primitive <Y>"
```

Record the reusable heuristic:

```bash
./bin/appleworm-mem learn -surface <binary:function> \
  -claim "Mitigation X can be bypassed by Y because Z; non-MTE M2 path proves controlled primitive" \
  -validated
```

On a host that cannot reproduce the MTE path (non-MTE only):

```bash
./bin/appleworm-mem observe -lead mie-bypass-<surface>-<build> \
  -surface <binary:function> \
  -strategy disasm-anchored-mitigation-audit \
  -outcome hold \
  -note "MTE_HOST_REQUIRED: primitive reproduced on non-MTE M2; needs MTE device to confirm bypass of tag checks"
```

## Evidence anchor

MIE is documented in Apple's official research:
- [Towards the next generation of XNU memory safety: kalloc_type](https://security.apple.com/blog/towards-the-next-generation-of-xnu-memory-safety/)
- [Memory Integrity Enforcement](https://security.apple.com/blog/memory-integrity-enforcement/)

This skill treats those mitigations as the target. The win is not the initial memory bug; it is a path that makes the mitigation fail to stop the bug.
