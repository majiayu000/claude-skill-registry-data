---
name: otis-annotate
description: >
  Annotate agent runs in the Otis app: open this week's agent runs to annotate, the first long annotation session or the Annotation room, and say how many are left. Say what the annotation found, the patterns ready to name and the failure modes waiting, which are answered in triage, and route this week's annotation findings there. Take a request to open the test run before launch, and say Otis cannot serve it yet. Labelling runs for a judge is otis-judge's; a reminder to annotate is otis-status's.
  Triggers on: "open this week's agent runs to annotate", "open this week's conversations to annotate", "the first long annotation session", "the Annotation room", "annotate agent runs", "annotate conversations", "what did our comments find", "route this week's annotation findings", "the test run in the Annotation room", /otis-annotate
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "annotate"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
