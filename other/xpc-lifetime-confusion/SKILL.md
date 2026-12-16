---
name: xpc-lifetime-confusion
description: Use for XPC/Mach service sandbox pivots, lifetime bugs, shared-memory TOCTOU, audit-token/PID auth, privileged-FD returns, or daemon-mediated operations. Requires denied baseline, service reach proof, victim artifact, and useful side effect.
---

# XPC Lifetime Confusion

Use for Apple XPC/Mach services reachable from sandbox, WebContent, BlastDoor, or another constrained client.

## 1. Service Profile
Capture:
- service name, launchd plist, binary path, entitlements, sandbox state
- allowed connection from attacker profile
- audit token/PID/UID/team-id checks in use
- message schema and object lifetime ownership

## 2. Denied Baseline
Before the XPC call, prove the caller cannot perform the target action directly:
- file open/list/write denied
- sandbox check denied
- TCC not granted
- public CLI/API cannot cause the same effect

## 3. Lifetime / TOCTOU Tests
Exercise valid objects first, then mutate:
- shared memory after validation before use
- file descriptor, bookmark, path, alias, or symlink swaps
- XPC object retain/release or reply lifetime
- PID/audit-token race assumptions
- object graph type/ownership confusion

## 4. Acceptable Artifact
Package only if the victim service returns or performs a useful capability:
- privileged fd, protected bytes, outside-sandbox write/read, TCC data, root-owned state change, or next-stage reachable primitive
- service-side crash only if it is exploitable and crosses a distinct victim boundary

Connection success, late-stage error, or service crash without capability is HOLD/NEG.

## 5. The loop

Record each result: `${MEM} observe -surface xpc:<service> -strategy <lifetime|toctou|authz> -outcome <crashed|leaked|flagged|hold|rejected> -note "<capability returned + denied baseline>"`. On a wall: `${MEM} learn -surface xpc:<service> -claim "<why the service re-validates size/auth / why there is no distinct victim>"`. Cross-check `known-walls` — the App-Sandbox MIG/XPC surface is largely audited (every reachable routine re-validates), so a new win needs a routine that genuinely skips the check.
