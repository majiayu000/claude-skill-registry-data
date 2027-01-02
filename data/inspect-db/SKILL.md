---
name: inspect-db
description: Inspect a live database with real SQL before reasoning from ORM schema files or writing any ad hoc SQL against it, resolving the connection from the project's own configuration and staying read-only unless explicitly asked to write.
argument-hint: "[table-or-question] [--write]"
---

## Context

DATABASE_URL presence: !`test -f .env && grep -q '^DATABASE_URL=' .env && echo "in .env" || echo "(none)"`

ORM marker: !`if find . -maxdepth 1 -name 'drizzle.config.*' -print -quit | grep -q .; then echo "drizzle"; elif test -f prisma/schema.prisma; then echo "prisma"; elif { test -f wrangler.jsonc && grep -q d1_databases wrangler.jsonc; } || { test -f wrangler.toml && grep -q d1_databases wrangler.toml; }; then echo "wrangler d1"; else echo "(none)"; fi`

Packages with a database directory or schema file: !`out=$(find . -name node_modules -type d -prune -o \( -type d \( -iname db -o -iname database \) -o -iname schema.prisma -o -iname schema.ts \) -print 2>/dev/null | head -10); echo "${out:-(none)}"`

## Instructions

**The one rule: the live database answers first.** Read it with targeted SQL before reasoning from the ORM schema, and treat any mismatch between the two as the finding. Before writing, open [examples/inspection.md](examples/inspection.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Read the ask** from `$ARGUMENTS`: a table name or a question about the data. The whole session is read-only unless `--write` or an explicit ask opts into mutations and schema pushes.
2. **Pick the connection route** from the probes, using the table in [references/connect.md](references/connect.md).
   - When the question names an environment (production, staging, a branch), confirm before querying that the host or branch behind the connection is that one, because a project's `.env` often points at a development copy.
   - On D1, `--local` and `--remote` are different databases. Name which one every query ran against.
3. **Read the live structure**: the tables, then the DDL of every table the query will read or join (`information_schema` or the platform equivalent), not only the one the user named.
4. **Read the live data** with targeted queries. Always use `LIMIT`, name the columns when a row is wide, and never dump a whole table into the transcript.
5. **Compare with the ORM schema files**, and report each difference as drift with both sides quoted. The live database is the authority for what exists, and the schema file for what the code expects.
6. **Write only when step 1 allows it.**
   - For an `UPDATE` or `DELETE`, `SELECT` the exact target rows first and report the count, run the mutation, then `SELECT` again to prove the effect.
   - For a schema push, run the ORM's push through the repository's own tooling per [references/connect.md](references/connect.md), then repeat step 3 to confirm that the live DDL moved.
7. **Report** the answer, the route and environment, the queries with what they returned, and any drift.

### Rules

- Connection strings and credentials never appear in output, including one the user pasted into the prompt. Name the host or the project instead.
