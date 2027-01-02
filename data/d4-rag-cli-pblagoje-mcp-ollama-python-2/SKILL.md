---
name: d4-rag-cli
description: "Use when indexing, checking status, cleaning, or starting the d4-ai-rag-intel MCP server."
---

# d4-ai-rag-intel CLI

Global repository policy, impact requirements, and MCP fallback behavior are in
`AGENTS.md`. This skill covers command syntax and server lifecycle only.

Indexes stay in `~/.d4/d4-ai-rag/vectors/<env>/<provider>/<database_id>/`
(override with `VECTOR_FOLDER`, `RAG_ENVIRONMENT`, `D4_RAG_HOME`). There is no
`.d4-ai-rag-intel/` folder in the repo.

`analyze` adds the current repo as a **source** in shared Chroma database
`default` unless `--db ID` is set. Multiple repos share one database for
cross-repo query.

```bash
d4-ai-rag init [-y] [--force] [--dry-run]   # Poetry project bootstrap (also: d4-ai-rag-intel init)
d4-ai-rag-intel setup [--workspace-root PATH] [--force]
d4-ai-rag-intel analyze [--repo PATH] [--db ID] [--force] [--embeddings] [--pdg]
d4-ai-rag-intel analyze --watch [--watch-interval 2]
d4-ai-rag-intel analyze --area-skills
d4-ai-rag-intel area-skills [--repo ID] [--limit 12]
d4-ai-rag-intel status
d4-ai-rag-intel list
d4-ai-rag-intel doctor
d4-ai-rag-intel clean --force [--repo ID]
d4-ai-rag-intel query "call graph" [--repo DB] [--source-id SID]
d4-ai-rag-intel context SYMBOL
d4-ai-rag-intel impact SYMBOL --direction upstream
d4-ai-rag-intel detect_changes [--scope unstaged|staged|all|compare]
d4-ai-rag-intel rename OLD NEW [--file PATH]           # dry-run preview + plan_token
d4-ai-rag-intel rename OLD NEW --apply --plan-token TOK
d4-ai-rag-intel route_map | tool_map | shape_check NAME | api_impact NAME
d4-ai-rag-intel trace FROM TO
d4-ai-rag-intel check [--relation IMPORTS]
d4-ai-rag-intel sql "SELECT name FROM ms_cg_symbols LIMIT 10"
d4-ai-rag-intel explain [TARGET]
d4-ai-rag-intel pdg_query controls|flows TARGET [--variable NAME]
d4-ai-rag-intel mcp
d4-ai-rag-intel mcp http [--host 127.0.0.1] [--port 8765]
d4-ai-rag-intel mcp stop
d4-ai-rag-intel mcp status
d4-ai-rag-intel source list [--database ID]
d4-ai-rag-intel source stale [--database ID]
d4-ai-rag-intel database compact --id ID
d4-ai-rag-intel benchmark [--database ID] [--cases cases.json]
```

`--pdg` builds source-scoped Python CFG / PDG / taint (`ms_pdg_*` tables). Omit
it to clear stale PDG for that source. After `analyze` or `clean`, reload the MCP
server. Set `D4_RAG_MCP_MAX_TOKENS` to truncate large MCP JSON responses.

## MCP client

Install the published package with `python -m pip install "d4-ai-rag[mcp]"` and use
the same interpreter in the client configuration.

```json
{
  "servers": {
    "d4-ai-rag": {
      "type": "stdio",
      "command": "C:/path/to/python.exe",
      "args": ["-m", "d4_ai_rag.intel.cli", "mcp"]
    }
  }
}
```

If `d4-ai-rag-intel` is on PATH, `d4-ai-rag-intel mcp` is also sufficient.
