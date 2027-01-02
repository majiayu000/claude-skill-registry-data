---
name: davinci-mcp-install
description: Install or reconnect the community DaVinci Resolve MCP on Windows. Use when setting up a new checkout or venv, repairing a stale `davinci-resolve` command or argument, or configuring OpenBot to use the verified local server. Do not overwrite an existing checkout or change the protected OpenBot Marketplace entry after a refusal.
license: MIT
metadata:
  version: "0.1.0"
  platform: windows
  hermes:
    tags: [DaVinci Resolve, MCP, Install]
---

# Install DaVinci Resolve MCP

The repository is the team's skills and tooling bundle; the community MCP is a separate upstream checkout. Use `D:\mcp-servers\davinci-resolve-mcp` as the preferred install location on this machine. Confirm with the user before selecting another version or replacing a directory.

## 1. Check before installing

- Read `.mcp.json` and inspect the configured command and first argument.
- Check the preferred directory and all previously configured/candidate directories. Never clone over an existing directory.
- A valid checkout must have origin `https://github.com/samuelgursky/davinci-resolve-mcp`, `src/server.py`, and its own working Python at `venv\Scripts\python.exe`.
- Check the checkout's Git status first. Preserve any local edits or untracked files; do not reset, clean, or delete them.
- Check the selected upstream tag and its release notes. Use the requested tag, or the latest official tag when the user asks for the current version.

## 2. Fresh installation

Run these commands only when the target folder does not already exist. Replace `<tag>` with the verified release tag:

```powershell
git clone --depth 1 --branch <tag> https://github.com/samuelgursky/davinci-resolve-mcp.git D:\mcp-servers\davinci-resolve-mcp
Set-Location D:\mcp-servers\davinci-resolve-mcp
py -3.13 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Keep the checkout's `resolve-advanced` dependency folder. It belongs to the main upstream server and is not the separate retired MCP that was removed from this repository.

## 3. Configure repository clients

For this repository, update only `mcpServers.davinci-resolve.command` and `args[0]` in `.mcp.json`, preserving its `env` and other settings. The expected values on this machine are:

```text
D:\mcp-servers\davinci-resolve-mcp\venv\Scripts\python.exe
D:\mcp-servers\davinci-resolve-mcp\src\server.py
```

Codex's `.codex/config.toml` should point to the same executable and server script. Other clients may have separate configuration.

## 4. Configure OpenBot and verify

Inspect the active OpenBot `davinci-resolve` entry. If `openbot.save_mcp_server` accepts the exact path change, preserve all existing environment settings. If it refuses because the entry contains protected keys, stop: do not remove keys, replace the record, edit its backing store, or use another route around the refusal. Report that the user must update `Marketplace > Apps > davinci-resolve` to the two paths above.

After configuration, start a fresh agent session and call `resolve_control get_version`. Compare `mcp.version` with the installed tag. If Resolve is closed, report live verification as pending. For Studio, set Preferences > System > General > External scripting to Local and restart Resolve before retrying. Do not delete an old checkout while any active client still points to it.
