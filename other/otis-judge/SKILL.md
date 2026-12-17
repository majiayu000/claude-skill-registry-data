---
name: otis-judge
description: >
  Read the judges a team chose for its failure modes: which clear their floors, why a judge is stuck below them or lapsed, which Otis has verified, and which are ready to mark tuned or archive, with the link in the Otis app. Say how many labels each judge needs and where to label runs for a failure mode, explain the floors, and say where an AI judge, a code judge or a signal is built. Read a judge's weekly rate and any move, a signal's daily counts and what changed the day one jumped. Also say which benchmark cases a judge grades, and take a judge that passed a case which later failed. The blind draw and rubrics are not served yet. Triage is otis-triage's; benchmark runs are otis-benchmark's.
  Triggers on: "which judges clear their floors", "why did the judge lapse", "mark the judge as tuned", "archive the judge", "label runs for a failure mode", "build a judge", "judge floors", "the blind draw", "rubric contest", "failure-mode rate", "add a signal on Otis", "why did the signal count jump", /otis-judge
---

Call the Otis MCP tool `getOtisWorkflow` with `name: "judge"`, then follow the instructions it returns. They are the current version of this workflow. Fetch them each time; do not work from an earlier copy.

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
