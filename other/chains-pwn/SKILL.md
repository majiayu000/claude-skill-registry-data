---
name: chains-pwn
description: "Pwn chains: stack overflow, heap UAF, protection bypass routes"
---

# chains-pwn · Binary-exploitation question-chain (L4 source index)

## When to use

- An unknown ELF in hand: use the protections to fix the overall exploitation route (pwn-stack)
- A menu-style interactive program: decide whether it's a heap challenge and pin the libc version (pwn-heap)
- All protections on: plan the two-phase "leak first, then exploit" (pwn-stack)
- Mid chain-build: bypassing Canary/NX/PIE/RELRO (pwn-exploit-chain)

## Iron rules

- The five checksec switches (Canary/NX/PIE/RELRO/symbols) decide the exploitation skeleton; the overall route precedes reversing detail (refs/pwn-stack.md)
- All protections on = the mandatory two-phase "leak first, then exploit"; all off = don't overcomplicate — complexity should be proportional to protections (refs/pwn-stack.md)
- Don't trust checksec alone: confirm segment permissions at runtime with vmmap; verify assumptions at runtime (refs/pwn-stack.md)
- A menu with add/delete plus malloc/free combos almost certainly means a heap challenge; once classified, pin the libc version first — the version decides every exploitation posture (refs/pwn-heap.md)
- Statically linked/musl/uclibc: don't apply glibc playbooks; treat it as "unknown-allocator reversing" from scratch (refs/pwn-heap.md)

## refs/ file list

- `refs/pwn-exploit-chain.md` — exploit-chain construction and protection-bypass decisions
- `refs/pwn-heap.md` — judging heap bugs (UAF/overflow)
- `refs/pwn-stack.md` — locating and exploiting stack overflows

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
