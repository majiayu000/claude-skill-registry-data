---
name: application-manager
description: Find, launch and close desktop applications (XDG desktop entries) through Personal OS. Use for "open Firefox", "what apps are running", or "close Spotify".
---

# Application manager

```sh
pc apps list --json          # installed applications (desktop entries)
pc apps search <term> --json
pc apps running --json
pc apps open <app-id>        # launches via the desktop's native mechanism
pc apps close <app-id>
pc fs open ~/Downloads       # a folder in the file manager, or a file in its default app
```

## Procedure

1. Resolve the user's words to an application id with `pc apps search`; if more than one
   matches, ask.
2. Opening is low risk; closing may lose unsaved work — confirm with the user and prefer a
   graceful close.
3. If the launch fails with CAPABILITY_UNAVAILABLE, the daemon lacks the graphical session
   environment; suggest `pc doctor`.
