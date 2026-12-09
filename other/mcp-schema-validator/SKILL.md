---
name: mcp-schema-validator
description: Strict JSON-schema validation for tool calls and argument payloads in MCP swarms.
---

# MCP Schema Validator

## Objective
Validate incoming tool call parameters against registered JSON Schema definitions before dispatching to handlers.

## Validation Gates
1. Type conformity (ensure strings, numbers, booleans match types).
2. Required fields presence.
3. Reject unexpected auxiliary parameters when `additionalProperties: false`.
