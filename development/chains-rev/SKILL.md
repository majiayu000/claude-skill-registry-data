---
name: chains-rev
description: "RE chains: static entry, unpacking, dynamic debug, algo recovery"
---

# chains-rev · Reverse-engineering question-chain (L4 source index)

## When to use

- An unfamiliar ELF/PE: fix the first-minute entry order (rev-static-entry, rev-deobf)
- Suspect packing/obfuscation: triage standard packers vs custom obfuscation (rev-deobf)
- static+stripped: symbol recovery and semantic localization (rev-deobf)
- Fix dynamic-debugging and breakpoint strategy (rev-dynamic-debug)
- Restore an algorithm/crypto (rev-algo-recover)

## Iron rules

- The zero-cost first-minute trio: file (arch/link/strip) → checksec (protections) → strings (leads); these three steps decide every later route (refs/rev-static-entry.md)
- static+stripped is the norm, not the exception: work back from the entry (__libc_start_main) and constants rather than searching by name (refs/rev-deobf.md)
- High entropy (>7.2) in large sections + signature section names (UPX0/UPX1) = packed: unpack first, then return to static flow (refs/rev-static-entry.md)
- Standard packers drop in seconds via the entry stub; custom obfuscation (junk code/control-flow flattening) is a long war — triage first, the investment differs by orders of magnitude (refs/rev-deobf.md)
- Menu text/format strings are treasure: cross-references land directly on command dispatch and core logic (refs/rev-static-entry.md)

## refs/ file list

- `refs/rev-algo-recover.md` — restoring algorithms/crypto
- `refs/rev-deobf.md` — deobfuscation and anti-anti-debug
- `refs/rev-dynamic-debug.md` — dynamic debugging and breakpoint strategy
- `refs/rev-static-entry.md` — static entry and target-function localization

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
