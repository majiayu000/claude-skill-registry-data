---
description: Show details of a renga issue
argument-hint: "<ID>"
---

# /renga-show

Show the full content of an issue.

Use `--json` when accessing structured fields (status, area, labels, etc.) programmatically. Use plain output only when displaying directly to the user.

```
renga show <ID> --json
```

The JSON includes `created_at`, `started_at` (first move to in-progress), and `closed_at` (last close; only while done), as RFC 3339 times with an offset, or `null` when unknown.
