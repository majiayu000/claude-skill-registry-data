---
description: List renga issues
argument-hint: "[--status open|pending|in-progress|done] [--area <area>] [--label <label>] [--milestone <milestone>] [--assignee <assignee>] [--json]"
---

# /renga-list

List issues. Defaults to open, pending, and in-progress.

Use `--json` when processing the result programmatically. Use plain output only when displaying directly to the user with no further processing.

```
renga list --json
```

With filters:

```
renga list --json --status open --area <area>
```

Each issue in the JSON includes `created_at`, `started_at` (first move to in-progress), and `closed_at` (last close; only while done), as RFC 3339 times with an offset, or `null` when unknown.
