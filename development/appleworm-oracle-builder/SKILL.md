---
name: appleworm-oracle-builder
description: >
  Turn arbitrary file writes, network-daemon probes, and other black-box sinks into environment
  fingerprinting oracles. Use when you have a write primitive or a parser that returns error
  differentials and need to map the target filesystem, runtime, or reachable sinks.
---

# Oracle Builder

An attacker-influenced write or probe is also an **oracle**: the way it fails leaks facts about the target. This skill operationalizes the Ethiack write-probe methodology for Apple targets.

## Oracle primitives

You can provoke path-resolution failures and read the differential:

| Probe | Success signal | Failure signal | What it tells you |
|---|---|---|---|
| Write to non-existent path | N/A (cannot succeed) | `ENOENT` / 404 / generic error | Which component is missing |
| Write to existing non-writable dir | N/A | `EACCES` / 403 | Path exists, no write permission |
| Write to existing file | overwrite succeeds | `EEXIST` (create-exclusive) | File exists |
| Write through a file as dir | N/A | `ENOTDIR` | Mid-path component is a file |
| Write to a directory path | N/A | `EISDIR` | Target is a directory |
| Long filename probe | N/A | `ENAMETOOLONG` vs success | Linux vs Windows filesystem |
| Read-only mount probe | N/A | `EROFS` | Path on read-only mount |

## Observable differentials

Production targets rarely return raw `errno`. Use side channels:

- HTTP status code / body length / latency
- Connection state (reset, hang)
- Application-side behavior changes after the probe
- Crash/no-crash in a consumer daemon
- Presence/absence of a file written in a previous probe

## Apple-specific fingerprinting probes

Use these to map an Apple target without guessing:

| Probe | Exists | Absent | Conclusion |
|---|---|---|---|
| `/.file` | macOS | — | likely macOS |
| `/System/Library/CoreServices/SystemVersion.plist` | macOS | — | confirms macOS |
| `/usr/lib/libSystem.B.dylib` | macOS | — | confirms macOS |
| `~/Library/LaunchAgents` | user-writable | — | user launchd path available |
| `/Library/LaunchDaemons` | root-owned | — | need root primitive |
| `~/.bash_profile`, `~/.zshenv` | user-writable | — | shell-profile sink available |
| `/Applications/*.app` or `~/Applications/*.app` | app bundles | — | potential helper overwrite |
| `node_modules/piscina/dist/worker.js` | Node app uses Piscina | — | worker-pool sink |
| `/System/Library/PrivateFrameworks/` | macOS system frameworks | — | confirms macOS layout |

## Workflow

1. **Calibrate**: send three probes whose outcome you already know (e.g., writable path, missing path, locked path) and record the response signature.
2. **Probe**: send candidate sink paths and classify responses using the calibrated signatures.
3. **Decide**: only attempt payload delivery on sinks the oracle confirms exist + writable + reachable by a real consumer.

## Required discipline

- Document every probe and its signature in the lead workspace.
- Never treat a single probe as proof; chain probes to narrow the environment.
- Distinguish the oracle process (your probe) from the victim process (the real consumer). A same-process error is calibration data, not a finding.
