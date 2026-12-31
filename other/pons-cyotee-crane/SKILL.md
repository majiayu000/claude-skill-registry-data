---
name: pons
description: "Pons token launch architecture, onchain integration, deployment discovery and user/creator operations."
---

# pons

Use this router for pons on Robinhood Chain: distinguish v1 pool-first launches from v2 curve-then-pool launches, then choose `pons-architecture` for generations and roles, `pons-integration` for ABI, events, indexing, and onchain calls, or `pons-operations` for user and creator flows. For standalone Uniswap V3/V4 work unrelated to pons, use those versioned routers; do not use operations for indexer/ABI work or integration for a product walkthrough. Read only the relevant topic; each linked file retains its own references and procedures.

Resolve a topic's relative references from that topic's directory. Repository rules and approved task scope take priority over general examples. Listing pons here does not add it to release scope, prove an audit, or verify live network state. No IndexedEx checkout is required.

| Topic | Guidance |
| --- | --- |
| pons-architecture | [pons-architecture](../pons-architecture/SKILL.md) |
| pons-integration | [pons-integration](../pons-integration/SKILL.md) |
| pons-operations | [pons-operations](../pons-operations/SKILL.md) |

Port provenance and family source inventory: [pons-family/SOURCES.md](../pons-family/SOURCES.md).
