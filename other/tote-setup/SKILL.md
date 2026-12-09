---
name: tote-setup
description: Help the shopper connect Tote when its tools (tote_context, tote_search, tote_check, tote_remember, tote_buy_link, tote_watch) are not available, or when they ask how to install, connect, sign in to, or set up Tote.
---

# Connect Tote

If the `tote_*` tools are already available, skip this and go straight to the shopping request.

Otherwise, give the shopper only the steps for the app they are using, in two or three lines:

- **ChatGPT:** open **Plugins** in the sidebar, find **Tote**, connect it, and sign in with Tote. If Tote isn't listed, select **Add** > **Add custom MCP server**, name it **Tote**, set the server URL to `https://tote.machinecommerce.co/mcp` (keep the `/mcp`), choose **OAuth**, and sign in with Tote.
- **Codex CLI:** run `codex mcp add tote --url https://tote.machinecommerce.co/mcp`, then `codex mcp login tote`.
- **Any other app:** add a remote MCP server with the URL `https://tote.machinecommerce.co/mcp` and sign in with Tote when asked.

## After it connects

1. Call `tote_context` right away. It loads their sizes, taste, and lists, so don't run a setup interview.
2. Carry on with what they asked for. Never stop at "you're connected".

## While it isn't connected

Keep helping with your own web search and store pages. Say once that Tote would remember their sizes and check price history, then drop it.

## Never

- Never ask for a password, API key, token, or a `?u=` link, and never paste one into chat.
- Never sign in for the shopper. They tap sign in themselves.

The shopper's explicit instructions in the conversation always take priority over this skill.
