---
name: process-manager
description: List, search, inspect and terminate processes on the local machine via Personal OS. Use for "what is using my CPU/RAM", finding a process, or stopping a misbehaving program.
---

# Process manager

```sh
pc ps list --json            # all processes (pid, name, user, state, cpu, memory)
pc ps top --json             # top consumers
pc ps inspect <pid> --json   # details: cmdline, exe, start time, children
pc ps kill <pid>             # SIGTERM by default; needs approval
```

## Terminating

1. Identify the process precisely (`pc ps inspect <pid>`); if several match a name,
   ask the user which one.
2. Prefer SIGTERM. SIGKILL must be explicit and justified (process ignores SIGTERM).
3. Termination is `dangerous`: expect `approval_required`; explain what will be killed
   and let the user approve. The daemon verifies process identity (PID + start time)
   so a reused PID is not killed by mistake.
4. Never kill system-critical processes (PID 1, display server, the Personal OS daemon)
   unless the user explicitly insists.

Permission: `processes.read` (default for agents) and `processes.terminate` (must be granted).
