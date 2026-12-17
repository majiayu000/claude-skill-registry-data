---
name: otis
description: >
  Consult Otis — this project's product-intelligence agent — about product usage, user behavior, metrics/analytics, surfaced insights, or saved knowledge. Otis holds the telemetry-derived insights, analytics, knowledge base, and project memory this coding agent doesn't; it returns a distilled answer plus a link to the Otis app. For the Otis benchmark use otis-benchmark, to compare versions of the agent or change its model otis-bakeoff, for errors waiting for triage otis-triage, for judges, their labels and failure-mode rates otis-judge, for the request map otis-requests, and for whether a shipped change held otis-rollout. To get started with Otis, see whether setup is done or what's next, use otis-status.
  Triggers on: "ask Otis", "what are users doing", "why are users...", "what does the data say", "biggest problem this week", "what do we know about...", /otis
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "consult"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

## If the Otis tools are missing

`getOtisWorkflow` comes from the Otis MCP server. Look for it among that server's tools, including any tools your agent loads on demand, before you decide it is missing.

If it is missing, do not attempt the workflow without it. Tell the user the Otis MCP server is not connected, give them the step for their agent, and ask them to sign in and try again:

- Claude Code: in Claude, add a custom connector under Customize > Connectors with the URL `https://app.runotis.com/mcp`, then restart Claude Code signed in with the same Claude account. Signed in with an API key: `claude mcp add --transport http otis https://app.runotis.com/mcp`, then `/mcp` to sign in
- Codex: `codex mcp add otis --url https://app.runotis.com/mcp`
- Cursor: open `cursor://anysphere.cursor-deeplink/mcp/install?name=otis&config=eyJ1cmwiOiJodHRwczovL2FwcC5ydW5vdGlzLmNvbS9tY3AifQ==`, or add `{"mcpServers": {"otis": {"url": "https://app.runotis.com/mcp"}}}` to `.cursor/mcp.json`
- VS Code: `code --add-mcp '{"name":"otis","type":"http","url":"https://app.runotis.com/mcp"}'`
- Gemini CLI: `gemini mcp add --transport http otis https://app.runotis.com/mcp`, then `/mcp auth otis` to sign in
- Any other agent: add `https://app.runotis.com/mcp` as a remote MCP server

If the server is already added, it may only need the user to sign in.

More detail: https://www.runotis.com/docs/integrations/mcp-server
