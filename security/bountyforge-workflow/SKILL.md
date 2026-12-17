---
name: bountyforge-workflow
description: Governed BountyForge operation through Niblit — doctor first, then read-only ledger/scans, then approval-gated workspace, package and submit.
---
# BountyForge workflow playbook

## Authority and scope
BountyForge is the bounty engineering platform at `D:\BountyForge\bountyforge-0.2.0-windows`.
It is a standalone tool with its own CLI (`bfg`), SQLite ledger and verification gate.
Niblit does not re-implement any of it: the governed capabilities call the real CLI.

Skills provide instructions; they do not grant permission. Every capability call is
still validated for workspace, scope, role, availability and approval by Core.

## Start with `doctor`
1. Call `bountyforge_doctor` before any other BountyForge work.
2. Read `summary`, `status` (`pass`/`warn`/`fail`) and `blocking`.
3. Interpret each check:
   - `PASS` — the dependency is present and usable.
   - `WARN` — the workflow can proceed, but something is degraded (for example the
     local Ollama model is not pulled, or no GitHub token is set). Report it; do not
     silently ignore it.
   - `FAIL` — a blocking problem. Stop and remediate before packaging.
4. Never claim readiness from a `WARN` alone, and never treat `ok: true` as readiness:
   `ok` only means the diagnostic ran; `ready` is the gate.

## Common remediations
| Check | WARN/FAIL meaning | Remediation |
| --- | --- | --- |
| `node` | Node older than 20.11 | Install Node >= 20.11 and re-run `doctor`. |
| `git` | Git not resolved (Windows fallback) | Install Git for Windows or set the configured git path. |
| `home` | State directory not writable | Fix permissions on `.bountyforge` or set `BOUNTYFORGE_HOME`. |
| `config` | Config/env conflict | Inspect `bfg config` (secrets are redacted) and fix precedence. |
| `model` | Chat/embedding model missing or Ollama unreachable | `ollama serve`, `ollama pull qwen3:8b`, `ollama pull nomic-embed-text`. |
| `source:opire` / `source:github` | Connector diagnostic | Check connectivity; a GitHub token raises the rate limit. |
| `skills` / `plugins` | Pack or plugin failed to load | Fix the offending pack; do not disable the loader. |
| `ledger` | SQLite ledger unreadable | Repair or move the ledger; never delete it to "fix" a read error. |

## Read-only work
- `bountyforge_ledger_status` — counts by source and status. No approval needed.
- `niblit_security_audit_repo_health_scan` / `..._saml_static_scan` — read-only scans
  over operator-registered repository ids.

## Approval-gated work
Every mutation needs the operator's approval authority **and** a one-time
`approval_id` bound to that exact tool. Without it the call is refused with
`approval_required` and nothing runs.

1. `bountyforge_package` — runs the verification gate and writes
   `patch.diff`, `PR_DESCRIPTION.md` and `manifest.json`.
   - The manifest always carries `approvedForPush: false`.
   - `--check` is not reachable from this surface: the gate runs the repository's
     own detected commands.
   - Exit codes are surfaced: `0` success, `3` no patch, `4` blocked by the gate.
2. `bountyforge_submit` — same bundle, still `approvedForPush: false`.
   `--publish` is not reachable: an agent cannot approve a push.
3. `bountyforge_workspace_clean` — removes one isolated workspace and records
   `meta.workspace.status = cleaned` in the ledger.

## Rules
- Repository paths must be absolute and inside the canonical BountyForge tree. The
  `.bountyforge` home (ledger, memory, secrets) is never a repository argument.
- Identifiers are identifiers (`opire:abc123`), never paths.
- Never pass secrets, tokens, `.env` contents, keys or certificates to any tool, and
  never reproduce them in a report.
- A blocking gate verdict (`FAIL`, `MISSING_REGRESSION_TEST`, syntax error, secret in
  the patch) means stop: report the exact rule ids and remediation.
- Treat `WARN` as a fact to report, not as permission to bypass the gate.

## Required report fields
For diagnostics: root, `bfg` version, every check with status/detail, summary and the
blocking names. For packaging: bounty id, repository path, gate verdict, test
results, `approvedForPush`, artifact paths and the exit code. State explicitly that
no push was authorised.
