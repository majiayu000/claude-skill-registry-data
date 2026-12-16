---
name: start-workstream
description: Use at the start of any Phase 2 (or later) workstream an agent is given.
---

# start-workstream

1. Read `CLAUDE.md`, your workstream's part of `docs/brief.md`, `docs/decisions/0007-phase-2-contracts.md`
   and the decision records for your package (`docs/decisions/0003-package-apis.md` at least).
2. Run `pnpm install`, then `pnpm check` once to confirm a green start.
3. Stay inside the paths your brief says you own. Never edit `packages/schema` (ask the lead),
   `packages/mcp/src/container.ts`, `tests/golden`, `docs/progress.md` or another package.
4. Before any new dependency, follow `dependency-check`. Use the `code-standards` checklist
   before every commit.
5. Commit in small steps on your own branch. Rebase on `origin/main` at least daily.
6. When done, stop with a "ready to merge" report: what changed, test and `pnpm check` output,
   new dependencies with version and license, and stills for anything visual. Then wait.
7. Merge only after the monitoring engineer's go-ahead, with `merge-to-main`.
