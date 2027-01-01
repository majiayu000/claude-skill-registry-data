---
name: no-check
description: Defer all tests and validation until the complete change is ready, then verify it before delivery.
disable-model-invocation: true
---

# Check after implementation

User-selected timing override: defer all test, build, typecheck, lint, format, and preview execution across parent and workers until the complete edit set (code, caller migrations, tests, docs) is finished, then run full project verification before delivery. Changes timing only—never waives required gates, scope, or remote approvals.

1. Pre-edit: read source, callers, tests, and check commands without running a baseline (stop and name any binding pre-edit gate conflict).
2. During edits: read and edit only across all writers (zero background watchers or intermediate runs; report unfinished work explicitly unverified if interrupted).
3. Post-edit: once all writers stop, execute every required project check and edge-case proof (rejecting empty selections or failed runs), finish any needed repair batch completely before re-running affected checks, and end the override with this request.
