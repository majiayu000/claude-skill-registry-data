---
name: code-cleanup
description: "Clean up existing code without changing behavior: a diff-scoped simplify pass (reuse, quality, efficiency, altitude reviewers; SAFE/CAREFUL/RISKY apply tiers; inline by default, parallel fan-out on large diffs), AI-slop cleanup in quick and full tiers (plan, regression-test behavior lock, delete-first passes, optional reviewer-only --review), Fowler code-smell heuristics, a repo-wide tech-debt and architecture audit with file:line findings, and a read-only repo deletion scan producing a quantified deletion/consolidation ledger. Use for deslop, simplify/clean up my changes, code-health questions, and deletion inventories — not for bug hunting or new features."
license: MIT
---

# Code Cleanup

## Definition of done

- The applicable reference's definition-of-done checks pass for the task

Routes across four code-health workflows. Pick the reference that
matches the task and follow it end-to-end.

## References

| Task                                                                            | Reference                                                   |
| ------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `deslop` / AI slop cleanup (quick branch-diff tier; full tier deletion-first, regression-safe, optional `--review`) | [slop-cleanup.md](references/slop-cleanup.md)         |
| Spot code smells (long methods, duplication, coupling, primitive obsession)     | [code-smells.md](references/code-smells.md) |
| Full tech-debt + architecture audit (report to stdout or a user-named path)     | [tech-debt-audit.md](references/tech-debt-audit.md)         |
| Repo deletion scan (read-only deletion + consolidation inventory, %-reduction ledger) | [repo-deletion-scan.md](references/repo-deletion-scan.md) |

## Routing

- **`deslop`, anti-slop, broad cleanup / slop in working code** → `slop-cleanup` (quick
  branch-diff tier for single-branch style slop, no plan or tests needed; full tier adds
  plan, behavior lock with tests, delete-first passes, evidence-dense report).
- **Design-level code health questions** → `code-smells` (heuristics,
  Fowler catalog, avoid generating code to "fix" smells).
- **Repo-wide debt / architecture audit** → `tech-debt-audit` (orient, audit 9
  dimensions, report with file:line citations to stdout or a path the user names).
- **Deep scan for deletable/consolidable code, quantified** → `repo-deletion-scan`
  (semantic-mismatch inventory with source/test deletion estimates and a finding
  ledger; read-only unless implementation is explicitly requested). Distinct from
  tech-debt-audit: this one counts deletable code, that one assesses architecture.

## Cross-cutting rules

- **Preserve behavior** unless the user explicitly asks for behavior changes;
  lock it with regression tests first whenever practical.
- **Prefer deletion over addition.** Reuse existing utilities before introducing
  new ones; avoid new dependencies unless asked.
- **Evidence over vibes.** Cite `file:line` for findings; a finding without a
  citation is a vibe.
- **Smallest scoped change.** One smell-focused pass at a time; do not bundle
  unrelated refactors.
- **Don't pad, don't sycophancy.** No "overall the codebase is well-structured"
  filler.
