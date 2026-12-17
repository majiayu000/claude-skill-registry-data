---
name: otis-triage
description: >
  Triage what waits in Otis: issues, whether a judge flagged an agent run or a task failed quietly, the patterns in the comments people leave on agent runs, and failure modes waiting for an answer. Show each one's line from counts and links, open today's flagged turn behind a time-sensitive issue, and say how each can be answered in the Otis app: Watch, Dismiss or Create test case. Also take requests to pin a failure or to draft failure modes from notes. Triage ends at the answer: a failure mode accepted with a code judge then waits for the team to set the code judge up in the Otis app. Building a judge and labelling runs for it are otis-judge's.
  Triggers on: "show the errors waiting for triage", "open the triage tasks", "triage the new quiet-failure issues", "open today's flagged turn", "a time-sensitive issue", "same-day push", "issues", "quiet failures", "patterns in our comments", "pin a failure", "draft failure modes from my notes", /otis-triage
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "triage"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
