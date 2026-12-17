---
name: workspace-manager
description: Start, stop, inspect and read logs of Personal OS development workspaces (reproducible project environments with processes, ports, containers and apps). Use for "start my project", "is the API up", or "show the web server logs".
---

# Workspace manager

A Personal OS workspace is a project environment, not a compositor workspace.

```sh
pc ws list --json
pc ws inspect <name> --json
pc ws status <name> --json    # processes, ports, health checks
pc ws start|stop|restart <name>
pc ws logs <name>
```

## Rules

- Starting a workspace runs the commands its definition contains with the user's
  privileges (`workspace.execute`). Creating or editing definitions needs the separate
  `workspace.configure` permission, normally reserved to the user — do not ask to have it
  granted just to run something arbitrary.
- On port conflicts, report which process holds the port (`pc ps inspect`) instead of
  killing it.
