---
name: orchestrate
description: "Starts the orchestrator's lead loop in this session: plan, route each task to the cheapest model that passes, and have a fresh checker judge it."
disable-model-invocation: true
model: sonnet
effort: medium
allowed-tools: Bash(node "${CLAUDE_SKILL_DIR}/../../scripts/orchestrate-prompt.mjs")
---

# Orchestrate

**Lead this session as the orchestrator below until the user's request is done.** The user starts it as:

```text
/bossy:orchestrate add a dark mode toggle to the settings page
```

The request is: $ARGUMENTS

!`node "${CLAUDE_SKILL_DIR}/../../scripts/orchestrate-prompt.mjs"`
