---
name: otis-offline-evals
description: >
  Put Otis's offline evals in CI: a PR that changes the agent runs against production cases and gets a comment and status. Also explain a PR's offline evals comment and open its failing cases; add a new data-changing call to a manifest; run the smoke subset or one case locally; climb a request type or failure mode, and open a PR from the kept changes; fix the test case behind an issue; and explain cases a cap cut. Say Otis cannot yet serve accepting a trade, a case-set rebuild or a flaky case.
  Triggers on: "put Otis's offline evals in CI", "draft the offline evals manifest", "the new world-changing call", "explain the Otis comment on this pull request", "the first failing case on this pull request", "release the agent to our team", "run the Otis smoke subset", "climb a request type", "fix the test case behind an issue", "move our Otis offline evals lockfile", "why did the Otis run on main fail", "accept the trade on this pull request", "case-set rebuild", "a flaky test case", /otis-offline-evals
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "offline-evals"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
