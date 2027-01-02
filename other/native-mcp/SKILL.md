---
name: native-mcp
description: "MCP client: connect servers, register tools (stdio/HTTP)."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [mcp, tools, integrations, stdio, http, server, configuration, model-context-protocol]
    related_skills: [hermes-agent, mcp-typescript-server, secure-agent-skills]
---

# Native MCP Client

Hermes Agent has a built-in MCP client that connects to MCP servers at startup, discovers their tools, and makes them available as first-class tools the agent can call directly. No bridge CLI needed -- tools from MCP servers appear alongside built-in tools like `terminal`, `read_file`, etc.

## When to Use

Use this whenever you want to:
- Connect to MCP servers and use their tools from within Hermes Agent
- Add external capabilities (filesystem access, GitHub, databases, APIs) via MCP
- Run local stdio-based MCP servers (npx, uvx, or any command)
- Connect to remote HTTP/StreamableHTTP MCP servers
- Have MCP tools auto-discovered and available in every conversation

For ad-hoc, one-off MCP tool calls from the terminal without configuring anything, use the `mcporter` CLI instead (optional Hermes skill: `hermes skills install official/mcp/mcporter`).

## Prerequisites

- **MCP support** -- ships with the standard Hermes install; no extra step needed.
- **Node.js** -- required for `npx`-based MCP servers (most community servers)
- **uv** -- required for `uvx`-based MCP servers (Python-based servers)

If the MCP dependencies are missing or damaged, repair the Hermes environment instead of running `pip` or `uv pip` in it:

```bash
hermes pm repair
```

## Quick Start

Add MCP servers to `~/.hermes/config.yaml` under the `mcp_servers` key:

```yaml
mcp_servers:
  time:
    command: "uvx"
    args: ["mcp-server-time"]
```

Restart Hermes Agent. On startup it will:
1. Connect to the server
2. Discover available tools
3. Register them with the prefix `mcp__time__*`
4. Inject them into all platform toolsets

You can then use the tools naturally -- just ask the agent to get the current time.

## Configuration Reference

Each entry under `mcp_servers` is a server name mapped to its config. There are two transport types: **stdio** (command-based) and **HTTP** (url-based).

### Stdio Transport (command + args)

```yaml
mcp_servers:
  server_name:
    command: "npx"             # (required) executable to run
    args: ["-y", "pkg-name"]   # (optional) command arguments, default: []
    env:                       # (optional) environment variables for the subprocess
      SOME_API_KEY: "value"
    timeout: 120               # (optional) per-tool-call timeout in seconds, default: 300
    connect_timeout: 60        # (optional) initial connection timeout in seconds, default: 60
```

### HTTP Transport (url)

```yaml
mcp_servers:
  server_name:
    url: "https://my-server.example.com/mcp"   # (required) server URL
    headers:                                     # (optional) HTTP headers
      Authorization: "Bearer sk-..."
    timeout: 180               # (optional) per-tool-call timeout in seconds, default: 300
    connect_timeout: 60        # (optional) initial connection timeout in seconds, default: 60
```

### All Config Options

| Option            | Type   | Default | Description                                       |
|-------------------|--------|---------|---------------------------------------------------|
| `command`         | string | --      | Executable to run (stdio transport, required)     |
| `args`            | list   | `[]`    | Arguments passed to the command                   |
| `env`             | dict   | `{}`    | Extra environment variables for the subprocess    |
| `url`             | string | --      | Server URL (HTTP transport, required)             |
| `headers`         | dict   | `{}`    | HTTP headers sent with every request              |
| `timeout`         | int    | `300`   | Per-tool-call timeout in seconds                  |
| `connect_timeout` | int    | `60`    | Timeout for initial connection and discovery      |

Note: A server config must have either `command` (stdio) or `url` (HTTP), not both.

## How It Works

### Startup Discovery

When Hermes Agent starts, `discover_mcp_tools()` is called during tool initialization:

1. Reads `mcp_servers` from `~/.hermes/config.yaml`
2. For each server, spawns a connection in a dedicated background event loop
3. Initializes the MCP session and calls `list_tools()` to discover available tools
4. Registers each tool in the Hermes tool registry

### Tool Naming Convention

MCP tools are registered with the naming pattern:

```
mcp__{server_name}__{tool_name}
```

Every character outside `A-Z a-z 0-9 _` (hyphens, dots) is replaced with an underscore, and names longer than 64 characters are shortened with a hash suffix. Hermes docs still show a single underscore (`mcp_server_tool`); check the names your session shows before writing them into a config.

Examples:
- Server `filesystem`, tool `read_file` → `mcp__filesystem__read_file`
- Server `github`, tool `list-issues` → `mcp__github__list_issues`
- Server `my-api`, tool `fetch.data` → `mcp__my_api__fetch_data`

### Auto-Injection

After discovery, MCP tools are automatically injected into all `hermes-*` platform toolsets (CLI, Discord, Telegram, etc.). This means MCP tools are available in every conversation without any additional configuration.

### Connection Lifecycle

- Each server runs as a long-lived asyncio Task in a background daemon thread
- Connections persist for the lifetime of the agent process
- If a connection drops, automatic reconnection with exponential backoff kicks in (up to 5 retries, max 60s backoff). After that the server is parked: its tools are removed and Hermes tries again after 5 minutes, then less often, up to once an hour
- On agent shutdown, all connections are gracefully closed

### Idempotency

`discover_mcp_tools()` is idempotent -- calling it multiple times only connects to servers that aren't already connected. Failed servers are retried on subsequent calls.

## Transport Types

### Stdio Transport

The most common transport. Hermes launches the MCP server as a subprocess and communicates over stdin/stdout.

```yaml
mcp_servers:
  filesystem:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/projects"]
```

The subprocess inherits a **filtered** environment (see Security section below) plus any variables you specify in `env`.

### HTTP / StreamableHTTP Transport

For remote or shared MCP servers. Requires the `mcp` package to include HTTP client support (`mcp.client.streamable_http`).

```yaml
mcp_servers:
  remote_api:
    url: "https://mcp.example.com/mcp"
    headers:
      Authorization: "Bearer sk-..."
```

If HTTP support is not available in your installed `mcp` version, the server will fail with an ImportError and other servers will continue normally.

## Security

### Environment Variable Filtering

For stdio servers, Hermes does NOT pass your full shell environment to MCP subprocesses. Only safe baseline variables are inherited:

- `PATH`, `HOME`, `USER`, `LANG`, `LC_ALL`, `TERM`, `SHELL`, `TMPDIR`
- Any `XDG_*` variables

All other environment variables (API keys, tokens, secrets) are excluded unless you explicitly add them via the `env` config key. This prevents accidental credential leakage to untrusted MCP servers.

```yaml
mcp_servers:
  my_server:
    command: "npx"
    args: ["-y", "my-mcp-server"]
    env:
      # Only this variable is added to the subprocess environment
      MY_SERVICE_TOKEN: "${MY_SERVICE_TOKEN}"
```

### Credential Stripping in Error Messages

If an MCP tool call fails, any credential-like patterns in the error message are automatically redacted before being shown to the LLM. This covers:

- GitHub PATs (`ghp_...`)
- OpenAI-style keys (`sk-...`)
- Bearer tokens
- Generic `token=`, `key=`, `API_KEY=`, `password=`, `secret=` patterns

Other credential formats (for example `github_pat_...`) are not in this pattern list, so do not rely on it as the only protection.

## Troubleshooting

### "MCP SDK not available -- skipping MCP tool discovery"

The MCP dependencies are missing from the Hermes environment. Rebuild it:

```bash
hermes pm repair
```

### "No MCP servers configured"

No `mcp_servers` key in `~/.hermes/config.yaml`, or it's empty. Add at least one server.

### "Failed to connect to MCP server 'X'"

Common causes:
- **Command not found**: The `command` binary isn't on PATH. Ensure `npx`, `uvx`, or the relevant command is installed.
- **Package not found**: For npx servers, the npm package may not exist or may need `-y` in args to auto-install.
- **Timeout**: The server took too long to start. Increase `connect_timeout`.
- **Port conflict**: For HTTP servers, the URL may be unreachable.

### "MCP server 'X' requires HTTP transport but mcp.client.streamable_http is not available"

The import failed. A transient failure recovers on the next connect attempt; if it persists, rebuild the environment:

```bash
hermes pm repair
```

### Tools not appearing

- Check that the server is listed under `mcp_servers` (not `mcp` or `servers`)
- Ensure the YAML indentation is correct
- Look at Hermes Agent startup logs for connection messages
- Tool names look like `mcp__{server}__{tool}` -- look for that pattern

### Connection keeps dropping

The client retries up to 5 times with exponential backoff, then parks the server and probes it again after 5 minutes, backing off to once an hour. `/reload mcp` retries at once. Check the server process and network connectivity.

## Examples

### Time Server (uvx)

```yaml
mcp_servers:
  time:
    command: "uvx"
    args: ["mcp-server-time"]
```

Registers tools like `mcp__time__get_current_time`.

### Filesystem Server (npx)

```yaml
mcp_servers:
  filesystem:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/documents"]
    timeout: 30
```

Registers tools like `mcp__filesystem__read_file`, `mcp__filesystem__write_file`, `mcp__filesystem__list_directory`.

### GitHub Server with Authentication

```yaml
mcp_servers:
  github:
    url: "https://api.githubcopilot.com/mcp/readonly"
    headers:
      Authorization: "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
    timeout: 60
```

`${VAR}` placeholders resolve from the environment (which includes `~/.hermes/.env`) when the server connects, so the token itself never sits in `config.yaml`.

This is GitHub's own hosted server; the `/readonly` path exposes only read tools. Drop it only when the task needs writes. The older npm package `@modelcontextprotocol/server-github` is archived and unmaintained, so don't give it a live token. Give the token only the scopes the task needs.

Registers tools like `mcp__github__list_issues`.

### Remote HTTP Server

```yaml
mcp_servers:
  company_api:
    url: "https://mcp.mycompany.com/v1/mcp"
    headers:
      Authorization: "Bearer ${COMPANY_API_KEY}"
      X-Team-Id: "engineering"
    timeout: 180
    connect_timeout: 30
```

### Multiple Servers

```yaml
mcp_servers:
  time:
    command: "uvx"
    args: ["mcp-server-time"]

  filesystem:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/dir"]

  github:
    url: "https://api.githubcopilot.com/mcp/readonly"
    headers:
      Authorization: "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"

  company_api:
    url: "https://mcp.internal.company.com/mcp"
    headers:
      Authorization: "Bearer ${COMPANY_API_KEY}"
    timeout: 300
```

All tools from all servers are registered and available simultaneously. Each server's tools are prefixed with its name to avoid collisions.

## Policy Enforcement and OPA Authorization

### Security Boundary: Exposure Is Not Authorization

Use Hermes' per-server MCP filtering (`mcp_servers.<name>.tools.include`) to reduce the tools exposed to the agent. This is a useful **allowlist and least-privilege control**, but it is not an authoritative authorization boundary: a caller that can reach an MCP server outside Hermes can bypass client-side filtering.

For privileged, multi-client, or remotely reachable MCP services, enforce authorization on the path to execution:

```text
Hermes / other MCP client → authenticated MCP proxy or gateway → OPA decision → MCP server or backend
```

Alternatively, enforce inside the MCP server or its downstream backend. Prefer both a client-side exposure allowlist and a server/proxy-side decision point for defense in depth.

### OPA Decision Pattern

Send OPA only trusted identity/session attributes established by the gateway or authenticated transport—not values asserted by the LLM—and the normalized tool request:

```json
{
  "principal": {"id": "user-or-workload", "auth_method": "oidc"},
  "request": {"server": "github", "tool": "create_pull_request", "arguments": {"repo": "org/service"}},
  "context": {"environment": "development", "session_id": "trusted-session-id"}
}
```

Expect structured decisions, not merely a Boolean: `allow`, redacted denial reason, argument constraints, approval requirements, policy revision, and an audit/correlation ID. Validate all argument constraints before forwarding the call. For sensitive operations, failure to reach OPA, a timeout, or an invalid response should deny by default.

**Hermes integration caveat:** do not present a hypothetical `mcp_policy` config section or pre-dispatch hook as a current built-in capability. If a Hermes-side dispatch hook is desired, treat it as a contribution/extension design. An MCP-aware proxy or server-side enforcement is the implementation route that does not require modifying Hermes.

### Audit and rollout

- Log every allow and deny decision with principal, tool, redacted/hashed arguments, policy version, decision ID, and correlation ID.
- Begin with an audited advisory/canary deployment only when the risk is acceptable; promote privileged operations to explicit fail-closed enforcement after testing expected requests and bypass attempts.
- Test direct calls to the MCP server/backend as well as calls originating through Hermes. A design that only blocks model-selected calls is not a complete security control.

## Sampling (Server-Initiated LLM Requests)

Hermes supports MCP's `sampling/createMessage` capability — MCP servers can request LLM completions through the agent during tool execution. This enables agent-in-the-loop workflows (data analysis, content generation, decision-making).

Sampling is **enabled by default**. Configure per server:

```yaml
mcp_servers:
  my_server:
    command: "npx"
    args: ["-y", "my-mcp-server"]
    sampling:
      enabled: true           # default: true
      model: "gemini-3-flash" # model override (optional)
      max_tokens_cap: 4096    # max tokens per request
      timeout: 30             # LLM call timeout (seconds)
      max_rpm: 10             # max requests per minute
      allowed_models: []      # model whitelist (empty = all)
      max_tool_rounds: 5      # tool loop limit (0 = disable)
      expose_client_tools: false # advertise extended sampling.tools capability
      log_level: "info"       # audit verbosity
```

Servers can also include `tools` in sampling requests, but only when you set `expose_client_tools: true`; enable it only for servers that support sampling tool callbacks. The `max_tool_rounds` config prevents infinite tool loops. Per-server audit metrics (requests, errors, tokens, tool use count) are tracked via `get_mcp_status()`.

Disable sampling for untrusted servers with `sampling: { enabled: false }`.

## Notes

- MCP tools are called synchronously from the agent's perspective but run asynchronously on a dedicated background event loop
- Tool results are returned as JSON with either `{"result": "..."}` or `{"error": "..."}`
- The native MCP client is independent of `mcporter` -- you can use both simultaneously
- Server connections are persistent and shared across all conversations in the same agent process
- After adding or removing a server, run `/reload mcp` in the session or start a new one. It asks for confirmation because it invalidates the prompt cache. A running gateway picks up `mcp_servers` changes on its own within about a minute
