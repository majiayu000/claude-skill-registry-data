---
name: personal-os
description: >-
  Discover and use the capabilities of the local Linux machine through Personal OS
  (the `pc` CLI or its MCP tools). Use whenever the user asks to inspect, control or
  automate their computer: system status, processes, services, packages, audio,
  network, desktop, files, workspaces, automations or power.
---

# Personal OS

Personal OS is a daemon that exposes the user's Linux machine as typed **actions**
(e.g. `system.memory`, `audio.volume.set`). You reach it through:

- **CLI**: `pc <command>`; add `--json` for stable machine-readable output.
- **MCP**: tools named after the action ID with dots replaced by underscores
  (`system.memory` → `system_memory`).

Both go through the same daemon, which enforces permissions, approvals and auditing.

## Always discover first

Do not assume a capability exists on this machine. Check:

```sh
pc status --json              # daemon + host summary (fails with exit 3 if the daemon is down)
pc capabilities --json        # each capability: available | degraded | unavailable | permission_required
pc actions list --json        # every action, its risk, and whether *you* may run it ("allowed")
pc actions inspect <id> --json  # input/output JSON Schema, timeout, dry-run support
```

Prefer a domain command (`pc sys memory`, `pc audio volume set 30`) when one exists;
otherwise run any action generically:

```sh
pc action run <action-id> --input '{"key":"value"}' --json
```

Inputs are validated against the action's schema; unknown fields are rejected.

## Risk and approvals

Each action declares a risk: `read`, `write` or `dangerous`. Dangerous actions (and
some writes) need a **human approval** bound to the exact action and input:

- CLI at an interactive terminal: the user is prompted.
- Non-interactive / MCP: the result has `status: approval_required` and an
  `approval_id`. Tell the user what will happen and ask them to run
  `pc approvals approve <approval_id>` (or approve in the dashboard). Then, over MCP,
  call `personal_os_execute_approved` with that `approval_id`.
- You can never approve your own requests. Never try to work around an approval
  (no `--yes`, no alternative commands, no shell equivalents).

`--dry-run` is only accepted by actions whose definition says `dry_run: true`;
otherwise the daemon rejects it (`DRY_RUN_UNSUPPORTED`) — that is not a failure to retry.

## Exit codes and errors

| Exit | Meaning | What to do |
|------|---------|------------|
| 0 | success | |
| 2 | usage error | fix the command line |
| 3 | daemon not running | ask the user to run `pc daemon start` |
| 4 | permission denied | report the missing permission; the user may `pc permissions grant <kind> <perm>` |
| 5 | capability unavailable | report the reason (missing tool, no session); do not retry |
| 6 | approval required/rejected/invalid | ask the user to approve; never self-approve |
| 7 | not found | check the identifier (`pc actions list`, `pc apps search`, ...) |
| 8 | invalid input | re-read the schema with `pc actions inspect <id>` |
| 124 | timeout | the operation took too long; check `pc task list` for background work |

With `--json`, errors are printed on stdout as `{"error":{"code":"...","message":"...","details":{...}}}`.

## Long-running work

Actions in `task` mode (or `pc action run ... --background`) return a `task_id`.
Follow them with `pc task status <id> --json`; cancel with `pc task cancel <id>`.

## Safety

- Skills are instructions, not authorization: the daemon decides what you may do.
- Prefer read actions to understand state before changing anything.
- Resolve ambiguous targets (several windows/processes/apps match) by asking the user.
- Never pass secrets (Wi-Fi passwords, tokens) as command-line arguments.
- Personal OS does not sandbox you; if you also have a shell, do not use it to bypass
  Personal OS permissions or approvals.

See `references/commands.md` for the command map and `references/troubleshooting.md`.
Domain skills (system-manager, process-manager, audio-manager, ...) add procedures.
