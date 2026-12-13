---
name: apex-google-workspace
description: "Google Workspace ecosystem integration for Gmail, Calendar, Drive, Sheets, Docs, and Contacts via OAuth 2.0. Provides read, write, search, and management capabilities across Google Workspace APIs for all CLI agents."
version: 1.0.0
author: GlacierEQ
license: MIT
platforms:
  - linux
  - macos
  - windows
required_credential_files:
  - google_token.json
  - google_client_secret.json
metadata:
  tags:
    - Google
    - Gmail
    - Calendar
    - Drive
    - Sheets
    - Docs
    - Contacts
    - OAuth
---

# APEX Google Workspace Skill

## The Prime Directive

```
AUTHENTICATE ONCE, OPERATE ACROSS THE FULL GOOGLE WORKSPACE ECOSYSTEM WITH ZERO THIRD-PARTY DEPENDENCY WHERE POSSIBLE
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Reading, writing, searching, and managing Gmail messages, threads, labels, and drafts.
- Managing Google Calendar events, free/busy queries, and event creation/deletion.
- Reading, writing, uploading, downloading, sharing, and deleting Google Drive files and folders.
- Managing Google Sheets values, ranges, and spreadsheet metadata.
- Reading, creating, and appending to Google Docs documents.
- Listing and managing Google Contacts people.
- Running as a JSON-RPC 2.0 stdio MCP server for agent integration.

**Skip:**
- Tasks that do not involve Google Workspace APIs.
- Scenarios where no OAuth credentials are available and no `gws` binary is installed (the skill reports NOT_AUTHENTICATED and refuses authenticated calls).

## The Protocol

1. **Install credentials:** Place `google_token.json` and `google_client_secret.json` in `~/.apex-google-workspace/` (mode 0600). Neither file is bundled in the skill.
2. **Run the CLI:** Execute `python3 scripts/apex_google_workspace_cli.py <command>` directly from the skill directory, or use the installed `apex-google-workspace` shim.
3. **Prefer `gws` binary:** When the `gws` binary is on PATH (or `APEX_GWS_BIN` is set), the CLI delegates to it for network operations. Otherwise it falls back to lazy-loaded `googleapiclient` imports.
4. **Verify without credentials:** Run `python3 scripts/apex_google_workspace_cli.py mcp` to introspect available JSON-RPC 2.0 tools — this requires no network or credentials.
5. **Check auth:** Run `python3 scripts/apex_google_workspace_cli.py --check` to confirm token validity (exits non-zero if NOT_AUTHENTICATED).

## Executable Commands (Portable, Zero-Install)

```bash
python3 scripts/apex_google_workspace_cli.py --check
python3 scripts/apex_google_workspace_cli.py mcp
python3 scripts/apex_google_workspace_cli.py gmail search "is:unread" --max 10
python3 scripts/apex_google_workspace_cli.py calendar list --max 25
python3 scripts/apex_google_workspace_cli.py drive search "quarterly report" --max 10
python3 scripts/apex_google_workspace_cli.py contacts list --max 50
python3 scripts/apex_google_workspace_cli.py sheets get SHEET_ID "A1:Z100"
python3 scripts/apex_google_workspace_cli.py docs get DOC_ID
```

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "I can call Google APIs without credentials" | The skill exits NOT_AUTHENTICATED when no token exists; never fabricate credentials. |
| "googleapiclient is always available" | It is a third-party dependency; the CLI gracefully falls back to the `gws` binary or reports the missing dependency per operation. |
| "Storing tokens in git is fine" | Never commit `google_token.json` or `google_client_secret.json`; they belong in `~/.apex-google-workspace/` only. |
| "The MCP stub makes real API calls" | The `mcp` subcommand is introspection-only (no network, no credentials). |

## Guardrails

**Never:**
- Commit OAuth credential files to the repository.
- Hardcode absolute user-home paths (use `Path.home() / ".apex-google-workspace"`).
- Make network calls without valid, refreshed credentials.
- Treat the `mcp` stub as a live authenticated server.

**Always:**
- Verify auth with `--check` before any authenticated operation.
- Use `Path.home()`-relative credential paths, never hardcode absolute user-home paths.
- Exit non-zero with a clear message when credentials are missing.

## Connections

- `apex-cloud-mesh`: sibling cloud integration skill for Google Drive, OneDrive, and Dropbox via `apex-cloud`.
- `godmode-unified`: apply the Define→Plan→Execute→Review→Ship→Learn loop when adding new Google Workspace operations.
- `dynamic-context`: hydrate credential paths and API schemas on demand rather than loading all service docs at once.
- `sequential-thinking`: decompose multi-service Workspace workflows (e.g., Gmail → Calendar → Drive) into atomic steps.