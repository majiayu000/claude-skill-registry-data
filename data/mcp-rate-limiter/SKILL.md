---
name: mcp-rate-limiter
description: Token-bucket and leaky-bucket rate limiting implementations for Model Context Protocol servers.
---

# MCP Rate Limiter

## Objective
Protect sensitive external tools, databases, and third-party APIs from high-frequency agent tool-calling loops.

## Algorithms
1. **Token Bucket**: Allows burst capacity up to bucket size, replenishing at fixed tokens/second.
2. **Leaky Bucket**: Enforces a constant processing cadence, queuing excess requests.
3. **Response Headers**: Return standard `Retry-After` headers on HTTP 429 status.
