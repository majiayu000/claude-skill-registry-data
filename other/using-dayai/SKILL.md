---
name: using-dayai
description: "Inspect the prepared Day.ai integration, its MCP route and supported task procedure; this provider is currently disabled."
---

# Using Day.ai

This integration is disabled in the current Atlas build. Loading this guide does not enable
it, add an account or grant operations. Report that state when the user asks to use it.
Existing provider switches remain authoritative; use a different provider only when the user
authorizes that choice.

## Prepared execution route

The integration uses Streamable HTTP MCP through the provider's current tool list, authenticated with provider OAuth handled by Atlas.
The shared tools are `SearchAppActions` and `RunAppAction`; their names do not imply REST.
Its stable app identifier is `dayai`. Its display name is Day.ai.

If a future supported release enables this provider, discover the currently available account
and operation schema with `SearchAppActions`, then use the exact returned action and connection
with `RunAppAction`. Keep account permissions, selected sources, operation effects and runtime
review intact. Copying a vendor's own skill cannot supply missing capabilities or grants.

Read `references/workflows.md` for the prepared task procedure and `using-connected-apps` for
shared account, pagination and outcome rules. Credentials stay in Atlas's authenticated
transport. Sign-in and key setup use the connection interface, never ordinary chat or scripts.
