---
name: how
description: Explain how a subsystem works and where new code belongs. For the reasons behind it, use why.
disable-model-invocation: true
---

# How

Answer "how does X work?" from the codebase.

1. Spawn one `Explore` subagent whose brief carries `Switch: explorer`, the user's question, and this brief:

   > Explore the codebase and explain this area to a senior engineer who has not worked in it, well enough that they can start working in it confidently, including where new code of this kind belongs.

   If the scope is ambiguous, tell the user how you read it, give the subagent that reading, and go on.
2. Present its explanation without its `Status:` line or field labels, edited lightly for clarity or context from the conversation.
