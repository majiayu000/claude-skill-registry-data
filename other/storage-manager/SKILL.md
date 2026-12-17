---
name: storage-manager
description: Inspect disks, mounts, space usage and SMART health, and manage files in authorized directories through Personal OS. Use for "disk is full", "where did my space go", or moving/trashing files.
---

# Storage manager

```sh
pc disk list --json
pc disk usage --json
pc disk mounts --json
pc disk health --json         # SMART; may need privileges
pc fs list <dir> --json
pc fs search <pattern> --json
pc fs stat <path> --json
pc fs mkdir|copy|move|rename <...>
pc fs trash <path>            # preferred over deletion
pc fs restore <path>
```

## Rules

- File operations are limited to the directories the user authorized in
  `~/.config/personal-os/config.toml` (`[files] allowed_roots`). A path outside them fails
  with PERMISSION_DENIED — do not look for workarounds.
- Prefer trash over deletion; list what will be moved/trashed before doing it.
- Partitioning and formatting are not supported.
