---
name: json-schema-grounding
description: Strict JSON schema enforcement, type validation, and zero-epistemic-drift output constraints.
---

# JSON Schema Grounding

## Objective
Enforce deterministic type safety on all structured LLM responses using JSON Schema Draft 7 / Pydantic V2 definitions.

## Directives
1. Zero trailing comma tolerance.
2. Reject unspecified additional properties (`additionalProperties: false`).
3. Enforce range boundaries on integer and float parameters.
