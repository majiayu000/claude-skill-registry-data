---
name: davinci-mcp-update
description: Check or update the installed community DaVinci Resolve MCP. Use when the user asks to update the server, when its upstream release may have changed, or when diagnosing a stale installation. The check is read-only; apply only to a clean verified checkout and verify the newly started MCP session afterward.
license: MIT
metadata:
  version: "0.1.0"
  platform: windows
  hermes:
    tags: [DaVinci Resolve, MCP, Update]
---

# Update DaVinci Resolve MCP

Run from the repository root. The configured install is read from `.mcp.json`.

## Check

1. Read `mcpServers.davinci-resolve.args[0]` from `.mcp.json` to find the checkout.
2. Run `python scripts/check_mcp_update.py`. This compares the installed version with the newest official upstream tag and does not modify files.
3. Verify the origin is https://github.com/samuelgursky/davinci-resolve-mcp and the configured Python belongs to this checkout. Record the current tag and commit for recovery. Read the upstream release notes for the proposed release and check the install's `git status`.
4. If the result is `BLOCKED`, preserve local changes and stop. If `UNKNOWN`, report the connection issue and installed version. Do not force either case.

## Apply

Only when the checker reports `UPDATE` and the target checkout is clean, run:

```powershell
python scripts/check_mcp_update.py --apply
```

The script fetches the tags, checks out the selected release and installs its requirements into that checkout's venv. It leaves client configurations unchanged. Do not update by deleting/recloning the install or by resetting a dirty working tree.

## Verify

- Confirm the checker reports the updated version and run the configured Python with `-m pip check`. If the install failed after switching tags, report the partial change and prior commit before retrying.
- Restart the agent session; an already-running MCP process stays on its old code.
- Call `resolve_control get_version` in the new session and compare its `mcp.version` with the installed tag.
- If the repo config is current but the active OpenBot Marketplace entry is stale, use `davinci-mcp-install` to change that entry. Stop if OpenBot refuses the change; never work around protected settings.
