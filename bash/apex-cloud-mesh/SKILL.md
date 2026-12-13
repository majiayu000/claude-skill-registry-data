---
name: apex-cloud-mesh
description: "Multi-cloud storage mesh and inter-cloud movement control plane across Google Drive, Microsoft OneDrive, and Dropbox. Provides seamless read, write, copy, move, sync, stat, and forensic evidence ingestion capabilities for all CLI agents."
origin: GlacierEQ/apex-cloud
---

# APEX Multi-Cloud Storage Mesh

## Overview

The APEX Multi-Cloud Storage Mesh provides every CLI agent in the fleet (OpenCode, Kilo, Mimo, Hermes, Antigravity, Claude Code, Cline) with direct, seamless read, write, and inter-cloud movement capabilities across Google Drive, Microsoft OneDrive, and Dropbox.

## Architecture

1. **MCP Server (`apex-cloud mcp`)**: Standard JSON-RPC 2.0 stdio interface exposed to all MCP-compatible agents.
2. **System CLI (`apex-cloud`)**: Full-featured command-line utility for shell scripting and automation.
3. **Python SDK (`legal_sdk.cloud`)**: High-performance typed Python modules (`CloudStorageManager`, `CloudEvidenceIngester`).

## Supported Cloud Providers

- **Google Drive (`drive`)**: Personal Google Drive, Shared/Team Drives, and Google Cloud Service Accounts.
- **Microsoft OneDrive (`onedrive`)**: Personal OneDrive, OneDrive for Business, and SharePoint.
- **Dropbox (`dropbox`)**: Personal and Team Dropbox storage.

## Inter-Cloud Movement Capabilities

Agents can directly move, copy, and synchronize files and directories across different cloud providers without staging them on the local filesystem:

```bash
# Direct inter-cloud copy: Google Drive -> OneDrive
apex-cloud cp gdrive:CaseFiles/2026_Report.pdf onedrive:Archives/2026_Report.pdf --file

# Direct inter-cloud copy: Dropbox -> Google Drive folder
apex-cloud cp dropbox:Exports/ gdrive:Transfers/Exports/

# Direct inter-cloud move / rename
apex-cloud mv gdrive:Drafts/v1.docx onedrive:Final/v1.docx --file

# Continuous inter-cloud synchronization
apex-cloud sync gdrive:Backups/ onedrive:Mirrors/Backups/ --bwlimit 10M

# Cryptographic parity comparison across clouds
apex-cloud check gdrive:Evidence/ onedrive:Evidence/ --json
```

## Available MCP Tools

All CLI agents can invoke the following tools natively:

| Tool Name | Action | Parameters |
|---|---|---|
| `cloud_status` | Check health and active remotes | None |
| `cloud_list` | List directory contents | `remote_path`, `recursive` |
| `cloud_read` | Read text content from cloud file | `remote_file_path`, `max_bytes` |
| `cloud_write` | Write text content directly to cloud file | `remote_file_path`, `content` |
| `cloud_stat` | Query metadata (size, mod time, MIME) | `remote_path` |
| `cloud_search` | Search files across remote directory | `remote_path`, `query` |
| `cloud_mkdir` | Create remote directory | `remote_dir_path` |
| `cloud_delete` | Delete file or directory | `remote_path`, `is_dir` |
| `cloud_copy` | Inter-cloud copy (remote to remote) | `source`, `destination` |
| `cloud_move` | Inter-cloud move / rename | `source`, `destination` |
| `cloud_sync` | Inter-cloud folder synchronization | `source`, `destination`, `dry_run` |
| `cloud_compare` | Compare matching files between clouds | `source`, `destination` |
| `cloud_ingest_evidence` | Ingest into FRE 902 certified chain of custody | `remote_file_path`, `case_id`, `expected_sha256` |

## Forensic Evidence Ingestion

When collecting cloud ESI (electronically stored information) for litigation, use `cloud_ingest_evidence` or `apex-cloud ingest`:

```bash
apex-cloud ingest gdrive:ForensicAudit/compromised_account.log --case-id CIVIL-2026-0001
```

This automatically:
1. Downloads the artifact into verified local evidence storage.
2. Generates dual SHA-256 and SHA-512 cryptographic hashes under FRE 902(13)/(14).
3. Appends a tamper-evident entry into `ChainOfCustodyLedger`.
4. Tests against any known prior hash to detect spoliation under FRCP 37(e).

## Portable Self-Contained Execution (Zero-Install)

The complete pure-Python `apex_cloud` engine is bundled directly inside `scripts/apex_cloud/`. On any transferred machine without a global `apex-cloud` install, run:

```bash
python3 scripts/apex_cloud_cli.py status
python3 scripts/apex_cloud_cli.py list gdrive:
python3 scripts/apex_cloud_cli.py mcp
```

When `rclone` remotes are configured on the host, all inter-cloud operations execute live; on a fresh host without remotes configured, `status` reports cleanly without crashing.
