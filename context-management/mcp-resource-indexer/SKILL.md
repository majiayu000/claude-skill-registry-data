---
name: mcp-resource-indexer
description: Resource indexing and caching patterns for dynamic Model Context Protocol endpoints.
---

# MCP Resource Indexer

## Objective
Index heterogeneous MCP resource trees (files, DB rows, schemas) into in-memory bloom filters or trie structures for sub-millisecond retrieval.

## Principles
- Poll `resources/list` with adaptive TTL intervals.
- Cache binary attachments on local SSD offload mounts.
- Invalidate cache entries upon receiving `notifications/resources/updated`.
