---
name: token-budget-manager
description: Dynamic context window allocation, token reserve guarding, and graceful truncation protocols.
---

# Token Budget Manager

## Objective
Prevent context overflow exceptions by establishing dynamic headroom reservations (20% reserve) for agent generation and scratchpad operations.

## Architecture
- Static System Prompt: 5-10% of window.
- Ingested Documents / Tools: Up to 65% of window.
- Scratchpad / Chain-of-Thought: 15% of window.
- Completion Buffer: 10% reserved.
