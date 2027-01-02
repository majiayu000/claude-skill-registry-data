---
name: agentic-engineering
description: use when writing agent instructions or skills, improving coding agent workflows or preventing recurring agent mistakes through code, tools or CI
---

- keep [instructions and skills](instructions.md) short. skip advice agents already follow
- give agents the goal and constraints. let them choose the approach
- enforce rules with deterministic checks in CI and hooks
- if a rule is hard to check reliably, change the code so the mistake is impossible
- improve the examples agents copy and the tools they use to verify their work
- when it's worth learning from others, borrow patterns from the [list of experts](experts.md)
