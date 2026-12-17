---
name: automation-manager
description: List, inspect, run and review history of Personal OS automations (declarative sequences of actions with schedules and triggers). Use for "run work mode", "what automations exist", or "why did the backup fail".
---

# Automation manager

```sh
pc auto list --json
pc auto inspect <name> --json
pc auto run <name>            # same dispatcher, permissions and approvals as direct calls
pc auto enable|disable <name>
pc auto history --json
```

## Rules

- Automations cannot bypass permissions or approvals; a step needing approval pauses or
  fails according to its policy — report it to the user.
- Prefer `--dry-run` when the automation's steps support it to show what would happen.
- Creating or modifying automations requires `automation.configure`; scheduled runs need
  an explicit, limited authorization from the user.
