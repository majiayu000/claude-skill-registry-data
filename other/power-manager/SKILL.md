---
name: power-manager
description: Lock the screen, suspend, reboot or shut down the machine, switch the power profile (power-saver/balanced/performance) and set the battery charge limit through Personal OS. Use when the user asks for a power action, battery saving or a charge limit.
---

# Power manager

```sh
pc lock        # lock the session
pc suspend     # dangerous: approval required
pc reboot      # dangerous: approval required
pc shutdown    # dangerous: approval required

pc power profile --json            # active profile and supported ones
pc power profile power-saver       # or balanced / performance; no approval needed
pc power charge-limit --json       # current thresholds per battery
pc power charge-limit 80           # stop charging at 80%; approval + polkit password
pc power charge-limit 100          # remove the limit
```

## Rules

- Only perform power actions on explicit user request, never as a side effect.
- Before suspend/reboot/shutdown, warn about running tasks (`pc task list --status running`)
  and active workspaces (`pc ws list`), since they will be interrupted.
- Power profile changes are low risk; mention that power-saver slows the machine.
- The charge limit needs root: after the approval, polkit asks the user for their password
  in a desktop dialog. Some firmware resets it on reboot. Do not change it unasked.
- Suspend/reboot/shutdown always need human approval; you will receive an `approval_id` — ask the
  user to approve it. Rebooting or shutting down ends your own session too.
