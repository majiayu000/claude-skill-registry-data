---
type: Skill
name: hermes-mcp-orchestration
description: "MCP-first routing on the Hermes host: pick the right MCP server, tools/list then tools/call, honour the allowlist, confirm before writes."
license: GPL-3.0-or-later
metadata:
  type: Skill
---

# Hermes MCP Orchestration

The Hermes host is **MCP-first**: the agent reaches Cloudways, the NV oOS
operator MCPs, and WordPress through connected MCP servers instead of ad-hoc
CLI calls. This skill says *which server* to use, *how* to call it, and *what
discipline* to keep.

## 1. Server routing — pick the server for the task

| Task / target | MCP server | Notes |
|---|---|---|
| Cloudways account: apps, servers, git, deploy, cron, DB, backups | `cloudways` | streamable-http (`https://mcp.cloudways.com/mcp/`), `enabled: true` |
| A WordPress site (posts, media, users, options, plugins) | `wordpress-<site>` (`wordpress-mcp-*`) | per-site; discover in `tools/list` |
| The NV oOS console / operator loop | `nv-oos-console-<env>-agent` (e.g. `nv-oos-console-nixenv-agent`) | `enabled: true` |
| A specific managed site agent | `nv-oos-<site>-agent` | may be `enabled: false` — check before assuming |
| Reading the host config itself | — (host shell, not MCP) | `~/.hermes/config.yaml → mcp_servers` |

**Never guess a server is enabled.** `config.yaml → mcp_servers.<name>.enabled`
is the source of truth; disabled servers spawn nothing and expose no tools.
If the task's server is disabled, say so and stop rather than retrying.

## 2. Discovery → call (the loop)

1. **`tools/list`** on the chosen server — read the live tool names + schemas
   for *this* session. Never call a tool name from memory.
2. **Pick the narrowest tool** that answers the need.
3. **`tools/call`** with arguments that match the discovered schema.
4. **Check the result envelope** — a success payload vs an error; do not treat
   an error as success.

If `tools/list` returns no tool that fits, fall back to the REST/host path for
that server (e.g. `wordpress-mcp-operations` skill) instead of inventing a
call.

## 3. Allowlist contract (operator credential)

The NV oOS operator credential is **allowlisted** per tool:

- An out-of-allowlist `tools/call` is **denied** (`allowlist` error).
- On denial: **stop, do not retry**, and tell the user which tool/site was
  denied. Allowlisting is an operator action on the console side.
- Allowed tools on the operator proof: `tools/list` returns the allowlisted
  subset; `tools/call` to those succeeds.

## 4. Discipline

- **Read-first.** Prefer read tools (`list`/`get`/`describe`) before any write.
- **Confirm before writes.** Any create/update/delete/restart/deploy gets an
  explicit user confirmation first. Never auto-execute a destructive tool.
- **Batch independent reads** in one turn; **serialise writes** (one at a time,
  verify each).
- **Cache static reads** (e.g. site list, server list) within a session; don't
  re-list on every turn.
- **Least privilege** — call the tool that does the one thing, not a broad one.
- **No secrets in output** — tokens live in `config.yaml`/`.env` (0600); never
  echo them.

## 5. Common failures

| Symptom | Meaning | Action |
|---|---|---|
| `401` reconnect loop on `cloudways` | Cloudways API token expired/revoked in `config.yaml mcp_servers.cloudways.headers.X-Access-Token` | operator mints a new token (Cloudways console → CloudBot → API Access), patch header, restart gateway |
| `tools/call` denied (`allowlist`) | tool not on the operator credential allowlist | stop; operator allowlists it |
| server absent from `tools/list` | `enabled: false` or process not up | check `config.yaml` + host diagnostics skill |
| empty `tools/list` | server connected but exposes no tools (disabled) | confirm `enabled`, don't retry blindly |

## 6. Related

- Host diagnostics: `hermes/hermes-server-diagnostics` (on the host).
- WordPress MCP: `mcp/wordpress-mcp-operations`, `mcp/wordpress-mcp-auth`.
- Cloudways ops: `ops/cloudways-operations` (host skill), `nv-digital-cloudways-wpcli` (operator machine skill).
