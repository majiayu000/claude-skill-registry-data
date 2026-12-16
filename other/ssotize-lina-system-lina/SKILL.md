---
name: ssotize
description: "Audit and consolidate a fact that's scattered across places into one canonical source and replace the rest with references. Use when asked to find duplication, check consistency, locate the source of truth, deduplicate, consolidate, unify, or establish SSOT across artifacts or platforms. Starts read-only, reports the map and plan, then carries out what Git can undo and mutates the rest only after explicit approval."
---
Find every copy of one scattered fact, consolidate it into one canonical home, and replace the rest with references.

## Goal & Workflow
One scattered fact gets one canonical home and live references everywhere else (one-time repair). Starts read-only; the approval gate holds only what Git cannot undo or a person must decide.
1. **Name the truth:** specific fact, value, spec, decision, status, or definition (not whole documents).
2. **Audit read-only:** list all occurrences across artifacts/platforms; for candidate files run `node scripts/snapshot-candidates.mjs [--json] <path>...` (prints path, mtime, size, sha256; exits 2 on error) and report the table.
3. **Second enumeration:** search by synonym, alternate term, or second tool to catch missed copies.
4. **Classify:** exact copy, paraphrase, partial, stale, or contradictory.
5. **Choose canonical home:** most authoritative, best-maintained place closest to where the fact changes (extract new home if none qualifies; system-computed figures belong in that system, read dynamically or hidden rather than typed stale).
6. **Choose action:** `dedupe` (redundant copy), `reference` (link/import/source/include/shared config), or `reconcile` (disagrees, needs human call).
7. **Report & Gate:** present occurrence table, proposed canonical home + justification, unique details to fold in, contradictions, and exact plan. Go on to step 8 for each `dedupe` and `reference` whose files Git tracks in the person's work trees with no uncommitted change but the calling session's own; stop for explicit approval on a `reconcile` the sources and the person's record cannot settle, any other file (another platform, an untracked or modified file), and a trust/permission-boundary crossing.
8. **Re-check & Build:** rerun `snapshot-candidates.mjs` immediately before first write; if any candidate changed/missing/unreadable, stop and re-audit. Fold unique details into canonical home, reconcile approved values, replace duplicates with live references (transclude/link/import/read), and remove redundant copies (leave a 1-line pointer if removal orphans readers). Name in the report each changed file and the commit before the change, which undoes it.

## Rules & Verification
- Never pick canonical home by newest mtime; no-scatter / empty findings is a valid non-mutating success. Keep audit read-only until step 7 lets the build start; never silently resolve contradictions or drop unique copy details; confirm trust/permission-boundary crossings (private/public, customer/internal). Edit safely (assert target exists/report MISS, UTF-8/`PYTHONUTF8=1`, per-occurrence, AST/parser edits for code moves). Treat split read-only-audit vs mutating-artifact copies of one fact as SSOT scatter (propose folding audit into mutating artifact).
- Confirm: (1) audit reported before writes, and every write outside step 7's Git actions approved; (2) canonical home is complete and current; (3) all copies reference it and resolve; (4) no lost details or orphans; (5) contradictions reconciled or flagged; (6) final report states consolidated items, canonical home, read-only items, and open human decisions.
