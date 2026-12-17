---
name: otis-status
description: >
  Say what's next for you: your tasks, then open work, alerts and numbers, and what is new since you last asked (graded benchmark runs, new tools and kinds of request, the weekly readout), on request, each morning or as a reminder at a set time. Also say where things stand: the project's open work, each piece with its state, its next step and who it waits on, what is in flight for one agent, and whether onboarding is done. Take questions about whether the agent is ready to release or about the launch readiness checklist, and say Otis cannot answer these yet. Give the instrumentation status; whether it is correct is otis-verify's.
  Triggers on: "what's next", "where do things stand", "where does everything stand", "what's in flight", "are we done onboarding", "get started with Otis", "what does Otis need from me", "my Otis items", "what's new on Otis", "show my new Otis items each morning", "remind me of my Otis work at a set time", "is the agent ready to release", "launch readiness checklist", /otis-status
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "status"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
