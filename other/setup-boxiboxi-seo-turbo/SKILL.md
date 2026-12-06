---
name: setup
description: Connect SEO Turbo to Wriai and check it works. Use when the user asks to set up, connect, configure or test SEO Turbo or Wriai, or when another skill reports a missing API key.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, brand-profile.md -->

# SEO Turbo setup

Goal: the user ends with a working connection (or a clear reason why not), their sites listed, and a brand profile file.

Read `references/wriai-connection.md` first.

## Step 1: check the connection

Call `wriai_get_account`.

- **Works:** show plan, credit balance and renewal date. Go to step 3.
- **Tool not found:** the Wriai MCP server is not configured. Go to step 2, case A.
- **401 / invalid key:** go to step 2, case B.
- **Paid subscription required:** show the upgrade hint from `references/wriai-connection.md` and stop. Free-tier skills still work.

## Step 2: connect

Ask which app they use if it is not obvious, then give only the matching instructions.

**A. MCP server missing**

| App | Instructions |
|---|---|
| Claude Code with this plugin | The plugin already declares the server. Set the key (case B) and restart Claude Code. |
| Claude Code without the plugin | `claude mcp add --transport http wriai https://api.wriai.com/mcp --header "Authorization: Bearer YOUR_KEY"` |
| Codex | Add to `~/.codex/config.toml`: `[mcp_servers.wriai]` with `url = "https://api.wriai.com/mcp"` and `bearer_token_env_var = "WRIAI_API_KEY"`, then set the key (case B) and restart Codex. |
| Antigravity | Add to `~/.gemini/config/mcp_config.json`: `{"mcpServers":{"wriai":{"serverUrl":"https://api.wriai.com/mcp","headers":{"Authorization":"Bearer YOUR_KEY"}}}}`. Antigravity may not expand environment variables here, so the key goes in the file. Tell the user to keep that file private. |
| Cursor | Add to `.cursor/mcp.json`: `{"mcpServers":{"wriai":{"url":"https://api.wriai.com/mcp","headers":{"Authorization":"Bearer YOUR_KEY"}}}}` |
| Claude Desktop | Follow the Claude Desktop tab at https://wriai.com/api-docs/mcp?utm_source=seo-turbo&utm_medium=claude-skill (uses `mcp-remote`, needs Node.js 18+) |
| Claude.ai (web) | Not available yet: Claude.ai connectors need an OAuth sign-in, which Wriai does not offer yet. The skills still run in the Free tier. |

**B. Key missing or wrong**

1. Get a key: sign in at https://wriai.com/api-docs/mcp?utm_source=seo-turbo&utm_medium=claude-skill and use *Get your API key*. Keys need a paid plan, from $0.99.
2. Set it as an environment variable named `WRIAI_API_KEY`, then restart the app:
   - macOS / Linux: add `export WRIAI_API_KEY="wri_live_..."` to `~/.zshrc` or `~/.bashrc`.
   - Windows PowerShell: `[Environment]::SetEnvironmentVariable("WRIAI_API_KEY", "wri_live_...", "User")`, then open a new terminal.
3. Never paste the key into the chat; if the user does, tell them to create a new one in the dashboard, because the old one is now in the chat history.

After the restart, run step 1 again.

## Step 3: sites and brand profile

1. Call `wriai_list_sites`. Show a table: domain, platform, language, status, articles. Point out sites with status `connection_error`.
2. Look for `seo-turbo-brand.md` in the project root (Claude Code) or in the chat/project files.
   - Missing: offer to create it from the template in `references/brand-profile.md`. Pre-fill what you can from the site (name, domain, language) and ask only for the rest, in one message.
   - Present: read it and confirm the main facts in two lines.

## Step 4: finish

Summarize in 3-5 lines: tier, balance, sites, brand profile status, and the next skill to try (usually `audit` on the main site).
