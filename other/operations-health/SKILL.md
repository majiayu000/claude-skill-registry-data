---
name: operations-health
disable-model-invocation: true
description: "The operations kit's mechanical check: from the health of each service taken before and after a change, the same checks ran both times and every one is healthy after a change that was not rolled back."
---
Check that a change left its services healthy without judging the change: the same files give the same result, so the core can rerun it.

## Health files

`health-before.json` and `health-after.json` in the result folder each hold one JSON object.

- `taken_at`: when the checks ran, as `YYYY-MM-DDTHH:MM:SS` with optional fractional seconds and an offset (`Z` or `+09:00`).
- `checks`: one entry or more, each `{service, check, healthy}` with an optional `detail`. `service` and `check` are names: 1 to 64 ASCII letters, digits, `.`, `_` and `-`, starting with a letter or digit. `healthy` is `true` or `false`, as the health check itself answered. `detail` is a string with what the check saw, such as `HTTP 200 in 85 ms`.
- `rolled_back`, in `health-after.json` only: `true` when the change was undone before the after checks ran, else `false`.

No other key is allowed. A service and check pair stands once in a file.

```json
{"taken_at": "2026-12-15T10:04:30+09:00", "rolled_back": false,
 "checks": [{"service": "web", "check": "http", "healthy": true, "detail": "HTTP 200 in 85 ms"}]}
```

## Workflow

1. Before the change, run each health check the owner's config names for the services the change touches, and write `health-before.json`. A service may be unhealthy before: the change may be its fix.
2. After the change and its recovery, or after a rollback, run the same checks and write `health-after.json`.
3. From the result folder, run `node <skills>/operations-health/scripts/check.mjs`. It takes no arguments, reads the two files there and prints one JSON result.
4. Exit `0` with `passed`: both files list the same checks and every check is healthy after a change that was not rolled back. Exit `1` with `failed`: a check is unhealthy after, or the change was rolled back; `reasons` says which, the rollback first. Exit `2` with `invalid`: the files cannot be compared as written; fix each listed problem and rerun.

## Rules

- `invalid` covers a missing or unreadable file, a file that is not UTF-8 JSON or is no file inside the result folder, a missing or unknown key, a name or time that does not parse, a pair listed twice, a check in one file and not the other, and an after time earlier than the before time.
- A rollback is never a pass, even when every check is healthy again: the change did not hold. The result keeps `rolled_back` and the health after the rollback.
- Read the exit and the output's `result` together: `0` with `passed`, `1` with `failed`, `2` with `invalid`. Any other pair means the check did not run, and that is never a pass.
- The script reads only the two files and opens no address. The core reruns it on the run's uploads, so name both files under `artifacts`.
