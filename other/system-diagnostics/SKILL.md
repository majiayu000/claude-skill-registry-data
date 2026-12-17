---
name: system-diagnostics
description: Diagnose problems with the computer or with Personal OS itself using pc doctor, health checks, logs, the audit trail and capability discovery. Use when something is slow, broken, failing, or a pc command errors.
---

# System diagnostics

## Procedure

1. Personal OS itself: `pc doctor --json` (works even when the daemon is stopped;
   reports ok/warn/error per check without changing anything).
2. Daemon reachability: `pc daemon status --json`, `pc health`.
3. Host health: `pc sys health --json`, `pc sys metrics --json`.
4. What is (un)available and why: `pc capabilities --json` (read `availability.reason`).
5. Heavy consumers: `pc ps top --json` (see process-manager).
6. Failing services: `pc svc list --json`, then `pc svc logs <name>` (see service-manager).
7. Daemon logs: `pc daemon logs -n 200`. What was executed: `pc audit list --json`.

## Report

Summarise findings with evidence (values, error codes), the likely cause, and the
safest next step. Do not repair automatically: changes (restarts, package operations,
config edits) need the user's go-ahead and may require approval.
