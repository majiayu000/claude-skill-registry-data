---
name: otis-review-evals
description: >
  Review your hand-written evals against what your users actually ask: what they cover and what they miss. Also write a first eval file where there is none, and, on request, send their results to Otis. Write cases into your own runner, too, and draft fixtures for the tools those cases call. Take requests to audit your scorers against outcomes or to import golden cases as must-pass cases, and say that Otis cannot serve these yet. Putting the Otis benchmark (production evals built from real user requests) in CI is otis-benchmark's job.
  Triggers on: "write evals", "eval coverage", "audit our evals", "what does my eval suite miss", "set up evals", "add evals to CI", "write the cases into our runner", "draft fixtures", "audit our scorers", "golden cases", /otis-review-evals
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "review-evals"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
