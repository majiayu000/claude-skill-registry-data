---
name: supabase-schema-change
description: Use when changing Supabase tables, RLS policies or RPC functions for Arthava and keeping the Dart code in sync.
---

# Changing the Supabase Schema

Always Large work. Follow "Schema and migrations" and "Money" in
`docs/agents/data.md`.

1. **Plan:** grep the tables in `docs/database/schema.md`, and every use in
   `lib/` and `test/e2e/`. State affected data and how to roll back.
2. **Write** the idempotent migration: DDL, RLS, functions.
3. **Apply** after explicit user approval, or hand over the SQL and wait for
   confirmation.
4. **Sync** models, providers, services and `docs/database/schema.md`.
5. **Verify:** analyze, test, E2E for the feature. Check that another user
   can't read or write the rows. Report anything you couldn't check.
