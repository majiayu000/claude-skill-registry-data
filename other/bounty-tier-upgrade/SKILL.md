---
name: bounty-tier-upgrade
description: Use for every candidate before packaging, folding, or spending another cycle. Maps the current artifact to the highest provable Apple bounty class and the next concrete upgrade artifact.
---

# Bounty Tier Upgrade

Use this to push a candidate toward the largest defensible Apple Security Bounty impact.

## 1. State Current Ceiling

Name the strongest artifact already proven:
- S: 0-click RCE, kernel code execution, kernel Target Flag / task-port style control
- A: sandbox escape to user/root action, kernel primitive conversion, PAC/JOP-aware exploitation path
- B: TCC protected data bypass, TCC.db mutation, privilege escalation with concrete protected action
- C: partial sandbox escape, protected metadata/file-read side effect, chain-enabling info leak
- D: path/history leak, crash-only, local same-process library primitive, weak oracle

If the artifact is C/D, do not package until one upgrade attempt below has fresh evidence.

## 2. Upgrade Path

Pick the highest plausible next artifact:
- Side effect -> protected bytes, pixels, contacts, location, credentials, or TCC.db mutation
- TCC read -> denied baseline plus protected content; if write-capable, mutate user/system TCC.db and capture Target Flag
- Sandbox issue -> uid/root action, protected file write, privileged fd/state, or TCC-protected read from genuine App Sandbox
- Crash/parser -> distinct Apple victim, controlled address/value, read/write primitive, then auto-processing or 0-click delivery
- Kernel primitive -> task-port/fake-port read-write, Target Flag, PAC-resilient control-flow or data-only kernel impact
- PAC/MTE/heap state -> concrete grooming or data-only path that survives default runtime on the shipping target

## 3. Stop Conditions

A lower-tier classification needs a fresh wall:
- exact primitive reached
- exact higher-tier target attempted
- failed run artifact path
- at least one alternate shaper or delivery path
- root cause that explains why the higher tier is impossible without becoming a different bug

Without that wall, keep escalating instead of packaging.
