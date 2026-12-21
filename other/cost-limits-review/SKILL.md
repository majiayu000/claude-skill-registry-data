---
name: cost-limits-review
description: "Walks the spending checklist for each outside service and for Claude usage: what is free, what happens beyond it, and whether a cap exists."
disable-model-invocation: true
---

Review spending and limits.

1. List the outside services from the project's documents and configuration.
2. For each, check the official pricing pages: free amount, what happens beyond it, hard cap or only an alert. Say what you
   verified and when.
3. Look in the code for missing limits: size, count, rate, retries without an end, functions that can call themselves.
4. Fill `${CLAUDE_PLUGIN_ROOT}/templates/audit/SPENDING.md` and show it. You cannot see dashboards: list what the owner must check and set.
   Whether a cap is actually set goes only in a `*.local.md` file. Write nothing without a yes.
