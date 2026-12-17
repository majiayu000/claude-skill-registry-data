---
name: service-manager
description: Inspect and control systemd services (user and system) through Personal OS — list, status, logs, start, stop, restart. Use when a service is failing or needs restarting.
---

# Service manager

```sh
pc svc list --json                 # user and system units, distinguished by scope
pc svc status <name> --json
pc svc logs <name> -n 200          # journald; --follow to stream (humans only)
pc svc start|stop|restart <name>   # write; system units need polkit authorization
```

## Procedure

1. Confirm the exact unit and its scope (user vs system) from `pc svc list`.
2. Read status and recent logs before changing anything; report the error you see.
3. Restarting is a write action; system services require elevated privileges handled by
   polkit — the user may see an authentication prompt. Never use `sudo`.
4. After a change, re-check `pc svc status <name>`.

Do not stop services Personal OS depends on (`pc-daemon.service`), display managers or
networking without explicit user intent.
