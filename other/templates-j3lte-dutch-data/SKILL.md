---
name: <source-skill-name>
description: "<What data this covers and when to use it, written as triggers — the questions users ask (in Dutch and English), example phrasings, and 'even when <source> isn't named'. One paragraph, at most 1 024 characters; quote it if it contains a colon.>"
---

<!--
Template for skills/<name>/SKILL.md. Kept outside skills/ so the plugin never loads it.
Rules:
- Refer to tools by BARE name only (e.g. `cbs_query`), never with an `mcp__…` prefix: clients namespace differently.
- No shell commands or scripts: all data access goes through MCP tools, so the skill works in every client.
- Keep it short; move long reference material (code lists, table ids, API notes) to references/*.md and link it.
- Copy templates/agents/openai.yaml to skills/<name>/agents/openai.yaml (Codex picker name and description).
- Run `bun run scripts/skill-requires.ts` after creating the skill: it inserts the standard
  "Data access: MCP tools first, direct API as fallback" block (test/skills.test.ts checks for it).
- End with "## Direct API fallback": public endpoints and 3–6 ready-to-run requests, each verified live
  (test/skills.test.ts requires the section and an https URL in it).
-->

# <Source name>

<One or two lines: what the source is, who publishes it, licence/key requirements.>

Never quote figures from memory — query them.

## When to use

- <question type> → <tool>
- <question type> → <tool>
- Not this source: <adjacent need> → `<other-skill>`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| <find something> | `<source>_search` | `query`, `top` |
| <get details> | `<source>_info` | `id` |

## Workflow

1. <discover: search / list>
2. <understand: info / codes>
3. <fetch exactly the slice needed: filters, periods, top N>
4. <answer with citations>

## Interpreting results

- <what the output fields mean; which field says what was filtered>
- <units, rounding, provisional values, null vs 0>

## Gotchas

- <upstream quirks, limits, lags, renamed codes, boundary changes>

## References

- [references/<topic>.md](references/<topic>.md): <what is in it>

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). <Auth, format, rate limit.> Full behaviour and limits:
[references/<api>.md](references/<api>.md).

| Need | Request |
|---|---|
| <need> | `https://<host>/<path>?<query>` |

- <the two or three gotchas that make a hand-written request go wrong>
- Cite <the id> and <the public page URL>.
