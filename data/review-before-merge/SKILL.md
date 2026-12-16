---
name: review-before-merge
description: 'Second look before every merge and every go-live. Never your own work. Migration before merge.'
---

# Review before merge

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Read the change completely, not just the description.
2. Code: correctness, security, error cases, tests. Texts: evidence, style rules, customer data, links in cold emails.
3. Does the change contain a database migration? Then: migration as a file with a rollback, apply first, then merge. Never the other way round.
4. Checks green? Never with red checks, never force.
5. Record a verdict per state: pass / block with findings (file, line, reason). Block findings above medium risk.
6. Do deploys interrupt running work? Schedule the merge in a quiet time window.

Pure documentation changes may pass with a short look.
