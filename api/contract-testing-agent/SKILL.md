---
name: contract-testing-agent
description: Consumer-driven contract verification for MCP server schemas and REST endpoints.
---

# Contract Testing Agent

## Objective
Ensure that breaking changes to MCP server tools and API contracts are identified in local CI before downstream agent swarms consume them.

## Verification Gates
1. Export current tool schema snapshot (`tools/list`).
2. Compare against baseline schema using JSON-diff.
3. Flag any deleted properties, changed types, or newly required parameters as Breaking Changes.
