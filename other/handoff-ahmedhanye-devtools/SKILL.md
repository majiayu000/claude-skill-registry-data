---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Save a conversation handoff to `.scratch/handoff/<timestamp>-<topic>.md` following [agent-notes](../agent-notes/SKILL.md), covering current state, verified commit SHAs, blockers, and the next action.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
