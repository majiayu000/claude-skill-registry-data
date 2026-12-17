---
name: Designated workspace desktop engineering
description: Inspect and operate within Niblit's four-root designated desktop workspace jail.
---

# Skill: Designated workspace desktop engineering

## Purpose
Perform desktop inspection and approved engineering operations within the configured four-root Niblit jail.

## Root IDs
- `niblit-core`: `repositories/Niblit`
- `niblit-cloud`: `repositories/niblit-cloud-server`
- `niblit-lean`: `repositories/niblit-lean-algos`
- `niblit-gemini`: `integrations/niblit-gemini-mcp`

BountyForge is a separate governed installation and is not a desktop root.

## Selection
Resolve workspace in this order: explicit tool/step workspace → process/session default → client-profile default → persisted workspace mapping/default → governed fallback. Core validates the workspace against the principal's permissions. Each workspace maps to one of the four root IDs. An explicit root must agree with that workspace mapping.

Relative paths resolve only inside the selected root. Absolute paths must still resolve inside that same designated root. Reject UNC/device paths, traversal, alternate data streams, symlink escapes, secret files and unknown roots.

## Read-only versus mutation
- Read-only: `desktop_list_dir`, `desktop_read_file`, workspace/status/capability inspection and security scans.
- Approval-required: `desktop_write_file`, `desktop_run_bounded_command`, task/workflow mutations.
- Commands are server-side `COMMAND_PROFILES` only. Never accept arbitrary executable names or shell strings.
- Core intersects command profiles by both role and workspace. A configured command profile is not automatically permitted.

## Preservation
Before edits, inspect HEAD, branch, status and relevant diffs for every affected repository. Preserve all dirty and untracked work. The desktop write handler refuses to overwrite/append to dirty, untracked, ignored or unverifiable existing files; new files may be created under approval. Never reset, clean, stash, checkout, stage or commit unless the operator explicitly authorizes the exact operation.

## Approval caveat
Current desktop approvals are bound to tool name, TTL and single-use lifecycle, not target path/content/argv digest. They are not available through a safe metadata-only approval queue. Do not enable external-agent desktop mutations until digest binding and operator-visible review/revocation are implemented.

## Execution hygiene
Use bounded timeouts/output, fixed argument profiles, `shell=False`, isolated test temp directories and audit receipts. Propagate W3C Trace Context. Redact sensitive data.
