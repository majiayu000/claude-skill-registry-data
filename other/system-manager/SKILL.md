---
name: system-manager
description: Inspect and diagnose the local Linux system with Personal OS — OS and hardware info, CPU, memory, load, temperatures, battery, uptime and health. Use for "how is my computer doing", resource usage or system information questions.
---

# System manager

Use when the user asks about system health, resource usage, operating system or
hardware information.

## Procedure

1. Confirm the daemon is up and get a summary: `pc status --json`.
2. Check what is available on this host: `pc capabilities --json` (capability `system`).
3. Drill down with structured output:

```sh
pc sys info --json          # distro, kernel, CPU model, session/compositor
pc sys cpu --json           # per-CPU utilisation (computed from /proc/stat deltas)
pc sys memory --json        # RAM and swap in bytes
pc sys temperatures --json  # sensors (may be unavailable on VMs)
pc sys battery --json       # laptops only
pc sys metrics --json       # combined snapshot
pc sys health --json        # pass/warn/fail checks
pc uptime --json
```

If a subcommand is missing from `pc sys --help`, use `pc actions list --category system`
and `pc action run <id>`.

## Interpreting results

- Byte values are raw bytes; percentages are 0–100.
- High load relative to `cpu_cores`, swap in heavy use, or `used_percent` > 90 are
  worth reporting; suggest `process-manager` to find the cause.

## Errors

Exit 3: daemon down. Exit 5: capability unavailable (e.g. no battery) — say so, do not retry.

## Safety

All actions here are read-only (`system.read`). See `references/` for details.
