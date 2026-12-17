---
name: package-manager
description: Query and manage Arch Linux packages (pacman) through Personal OS — installed packages, search, info, pending updates, orphans, and approved install/remove/update operations.
---

# Package manager (Arch Linux)

```sh
pc pkg list --json
pc pkg search <term> --json
pc pkg info <name> --json
pc pkg updates --json      # pending updates (no database changes)
pc pkg orphans --json
pc pkg install <name>      # dangerous + privileged: approval and polkit
pc pkg remove <name>
pc pkg update              # full system upgrade
```

## Rules

- Arch does not support partial upgrades: never install a package after syncing the
  database without a full upgrade; use `pc pkg update` for upgrades, not per-package updates.
- Install/remove/update are never automatic: explain exactly what changes, then the user
  approves (`pc approvals approve <id>`) and authenticates through polkit.
- Check `pc pkg updates` and read news/changelogs the user cares about before upgrading.
- Do not remove orphans in bulk without listing them for the user first.
- AUR helpers are not driven by Personal OS.
