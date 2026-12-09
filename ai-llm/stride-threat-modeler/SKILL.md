---
name: stride-threat-modeler
description: STRIDE threat modeling methodology specifically tailored for LLM agents, tool integrations, and MCP protocols.
---

# STRIDE Threat Modeler for Autonomous Systems

## Objective
Systematically analyze AI agent systems across the 6 STRIDE attack vectors: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege.

## Threat Matrix
1. **Spoofing**: Identity hijacking of user or subagent personas.
2. **Tampering**: Modifying prompt prefixes, cached embeddings, or tool outputs in transit.
3. **Repudiation**: Unlogged autonomous actions; mitigated by mandatory cryptographic audit logs.
4. **Information Disclosure**: Accidental leakage of API tokens or system prompts via error stacks.
5. **Denial of Service**: Algorithmic complexity attacks inducing context window exhaustion.
6. **Elevation of Privilege**: Agent escaping tool call sandbox to access unauthorized host system APIs.
