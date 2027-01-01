---
name: principle-prove-it-works
description: Before declaring done, check the real deliverable, not a proxy.
disable-model-invocation: true
---

# Prove It Works

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can (**build-the-lever**), and keep its output where the human can see it.
