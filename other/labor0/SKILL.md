---
name: labor0
description: "Use the bot account, publish the task as standalone or stacked PRs, then merge eligible PRs linked to the current thread. Start only when a human explicitly invokes $labor0 or /labor0."
disable-model-invocation: true
---

# labor0

Only a human's direct invocation of `$labor0` or `/labor0` requests all three
skills. A mention, a request to edit or explain the skill, or an automated
request does not start it.

Invoke these skills in order in the same thread. Follow each linked
`SKILL.md` with the original request and constraints. If a step is blocked,
stop before the next one.

1. [$use-bot-account](../use-bot-account/SKILL.md)
2. [$parallel-prs](../parallel-prs/SKILL.md)
3. [$merge-thread-prs](../merge-thread-prs/SKILL.md)
