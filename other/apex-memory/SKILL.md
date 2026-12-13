---
name: apex-memory
description: "Use when storing, recalling, or graphing persistent semantic memory with SQLite WAL vector search, BM25+, Reciprocal Rank Fusion (RRF), MMR diversity reranking, Hebbian synaptic reinforcement, directed KnowledgeGraph traversal, SHA-256 portable shards, or stdio MCP JSON-RPC 2.0."
---

# APEX Memory — Portable Sovereign Semantic Memory Engine

`apex-memory` ships the **complete, zero-dependency pure-Python stdlib semantic memory & knowledge graph engine** bundled directly in `scripts/apex_memory/`. Transfer this skill folder to any machine with Python 3 and immediately run hybrid vector/BM25/RRF retrieval, Hebbian association networks, directed graph traversals, cryptographic shard exports, and a live stdio MCP JSON-RPC 2.0 server.

## The Prime Directive

```
PERSIST, ASSOCIATE, AND RECALL VERIFIED KNOWLEDGE ACROSS SESSIONS WITH ZERO DEPENDENCIES
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Persisting and retrieving facts, decisions, code context, or evidentiary records across sessions using SQLite WAL storage.
- Running hybrid lexical (BM25+) + dense subword n-gram cosine similarity fused via weighted Reciprocal Rank Fusion (RRF) and MMR reranking.
- Building and traversing typed directed Knowledge Graphs (shortest path, weighted Dijkstra, k-hop subgraphs, Personalized PageRank).
- Exporting or verifying SHA-256 tamper-evident portable memory shards across machines.
- Launching a portable stdio MCP JSON-RPC 2.0 memory server on any host.

**Skip:**
- Ephemeral scratch variables that do not need cross-session persistence or retrieval.

## The Protocol

1. Run the bundled CLI via `python3 scripts/apex_memory_cli.py <command>` (or `apex-memory <command>` when installed globally).
2. Store structured memories with explicit `--tags`, associate related concepts via Hebbian edges, and query via `recall` or `query`.
3. Export tamper-evident JSON shards via `consolidate` when moving memory state across hosts.

## Portable CLI & MCP Commands (Zero-Install)

```bash
python3 scripts/apex_memory_cli.py info
python3 scripts/apex_memory_cli.py remember mem-001 "SQLite WAL enables concurrent readers" --tags sqlite wal
python3 scripts/apex_memory_cli.py recall "concurrent sqlite readers" --top-k 5
python3 scripts/apex_memory_cli.py associate mem-001 mem-002 --delta 0.5
python3 scripts/apex_memory_cli.py consolidate shard-001 -o ./shard.json
python3 scripts/apex_memory_cli.py mcp
```

## Architecture

| Layer | Module (`scripts/apex_memory/`) | Capability |
|---|---|---|
| Storage & Retrieval | `substrate/vector_store.py`, `bm25.py`, `fusion.py` | SQLite WAL, subword embeddings, BM25+, weighted RRF, MMR |
| Neural Association | `synapse/hebbian.py`, `network.py` | Hebbian co-activation reinforcement, exponential decay, associative recall |
| Relational Graph | `graph/knowledge_graph.py`, `traversal.py` | Directed typed entities/relations, shortest path, k-hop, PPR |
| Portability | `federation/consolidator.py` | SHA-256 tamper-evident JSON shard export/import |
| Protocol | `mcp/server.py` | Stdio JSON-RPC 2.0 MCP server (7 tools) |

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "We need Pinecone, Qdrant, or PyTorch for hybrid semantic search" | `scripts/apex_memory/` runs real BM25+ + subword cosine + RRF + MMR in pure Python + SQLite3. |
| "Memory state cannot move cleanly between machines" | `consolidate` produces SHA-256 verified portable JSON shards. |
| "Flat grep is equivalent to associative recall" | Hebbian co-activation and k-hop KnowledgeGraph traversal surface linked context that exact string search misses. |
| "MCP requires a heavyweight Node or Docker server" | `python3 scripts/apex_memory_cli.py mcp` runs a live stdio JSON-RPC 2.0 server with zero external packages. |
| "Memory recalls are automatically current ground truth" | Treat recalled entries as navigation; verify against live source state (E0). |

## Guardrails

**Never:**
- Hardcode absolute user-home or host-specific database paths inside `scripts/apex_memory/`.
- Confuse cached memory entries with current source reality without live verification.

**Always:**
- Pass explicit `--db <path>` or portable `$HOME`-relative database paths.
- Verify shard SHA-256 integrity on import/export.

## Connections

- `apex-orchestration-continuity`: uses `apex-memory` for cross-session mission handoffs and semantic continuity.
- `dynamic-context`: pairs with hybrid recall to hydrate context without flooding token budgets.
- `godmode:completion-gate`: verify live persistence across process restarts before claiming completion.
