---
name: database-work
description: Designs and changes databases safely (schema, migrations, queries, backups). Use when touching tables, migrations, SQL or data.
---

# Database work

1. Find the engine, schema source (migrations or a dump) and how changes are applied; follow the repository's migration tool.
2. Schema changes go through versioned migrations that can be rolled back; never edit applied migrations.
3. Back up before destructive changes; run on a copy first; wrap multi-step data changes in a transaction.
4. Queries: parameterized only (no string concatenation), explicit columns, indexes for filters and joins, check the plan (`EXPLAIN`) on large tables.
5. Constraints belong in the schema (keys, NOT NULL, unique, foreign keys), not only in code.
6. Never put real data, connection strings or credentials in the repository. Ask before any production change or deletion.
