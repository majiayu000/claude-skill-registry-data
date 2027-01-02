---
name: review-migrations
description: Reviews SQL migration files.
---

# Review migrations

Source: copied from example-org/agent-skills (MIT license), folder skills/review-migrations.

You MUST read every migration file in the pull request. CRITICAL: check that each migration that
adds a column with a default value on a large table is split into steps that do not lock the
table for a long time, because a lock on a table that the application writes to all the time will
make requests wait and fail while the migration runs, which users see as an outage.

Check that each migration can be rolled back. Report each problem with the file and line.
