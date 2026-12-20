---
name: mnc-data-model
description: 'Design tables, indexes and migrations with a rollback path, using expand-then-contract for live systems. Use when adding or changing database tables, columns, indexes or stored documents.'
---

# Data model and migrations

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the entities, keys, relations and the queries that will run most. Indexes follow the queries.
2. For a live system, use expand then contract:
   1. add new columns or tables (nullable or with defaults);
   2. write to both old and new;
   3. backfill in batches;
   4. read from new;
   5. remove old in a later release.
3. Every migration has a down step, or a written reason it cannot.
4. Test the migration on a copy with realistic size (`mnc-local-sim` seeds data). Time it.
5. Note locks: on large tables, avoid operations that lock the whole table; use the database's online options.

## Rules

- No destructive migration in the same release as the code that stops using the data.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "data model designed"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
