---
name: bubu-data-mcp
version: 2.0.0-mrna
π-anchor: 0cf10e83d2d05646
description: |
  BUBU DATA MCP: file vault + native repositories at the configured DATA
  endpoint. Activate for: file list/read/upload, folders, branches, commits,
  workspaces, merges, exports, MCP auth/transport errors. Needs MCP JSON-RPC
  over HTTP.
  **Transcripts:** 6, lazy via intent table (default: files-vault).
metadata:
  openclaw:
    emoji: "🗄️"
    transcripts: [auth-connection, files-vault, uploads-large, repo-workspace, repo-review-ops, troubleshoot]
    default-transcript: files-vault
    immutable-core: true
---

# BUBU DATA MCP — Core DNA

## Core Rule
**Never load a transcript until the intent table points there.**

## Connection Baseline
Stateless Streamable HTTP: JSON-RPC 2.0 via POST only (no SSE/DELETE; GET/DELETE → 405). Protocol `2025-06-18`/`2025-03-26`; server `bubu-data` 2.3.7 (49 tools) — verify via `initialize`+`tools/list`. Scope: relative paths inside the assigned root.

## Intent Table (Promoter → Transcription)
| Intent / Keywords | Transcript |
|--------|-----------|
| connect, initialize, ping, oauth, bearer, handshake | `references/auth-connection.md` |
| list, read, folders, write text, permissions, code files | `references/files-vault.md` |
| upload, base64, URL import, large files, chunked, finalize | `references/uploads-large.md` |
| repo, branch, checkout, workspace, commit, diff, rebase | `references/repo-workspace.md` |
| change request, review, merge, export, grants, limits | `references/repo-review-ops.md` |
| 401, 403, 405, 429, -32001, expired token, isError | `references/troubleshoot.md` |

## Immutable Rules (DNA)
1. **Discover first:** `tools/list` + `files_stat` (`/`) before assuming prefixes/permissions.
2. **Secret hygiene:** never log/expose tokens, auth headers, signed URLs (Vault 1 h / repo 15 min).
3. **Vault ≠ repo:** vault uploads never sync repos; use `repo_import_vault`.
4. **Path discipline:** relative paths only — no `/`-prefix, `.`, `..`, backslash; `/` = root list/stat only.
5. **One transcript per turn:** self-contained; never load a second unless intent changes.

## Verification
Anchor file: `bubu-data-mcp.lock.json` (single registry).
