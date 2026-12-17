---
name: otis-bakeoff
description: >
  Run a bake-off on the Otis benchmark: compare two to four versions of the agent, such as the current model and a new release, on the same cases for quality and cost. Declare the arms, read the harness parameters an arm sets, open the pull request that runs it, and explain its estimate and its report. Also open a pull request that swaps the agent's model. Take requests to label the blind draw or record the pick, and say Otis cannot serve these yet. Putting the benchmark in CI and explaining a pull request's benchmark comment are otis-benchmark's; whether a shipped change held is otis-rollout's.
  Triggers on: "run a bake-off", "compare two models on the Otis benchmark", "the bake-off report", "record the pick", "label the blind draw for the bake-off", "swap the agent's model", "change the model to the new release", /otis-bakeoff
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "bakeoff"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
