---
name: mcp-schema-migrator
description: Forward and backward compatibility migration pattern for Model Context Protocol tool schemas.
---

# MCP Schema Migrator

## Objective
Safely evolve MCP tool parameter signatures without breaking existing agent prompts or running client sessions.

## Migration Principles
1. Never rename or delete required fields without a deprecation window.
2. New fields MUST have sensible defaults (`required: false`).
3. Maintain aliases for renamed tools for at least 1 major version.
