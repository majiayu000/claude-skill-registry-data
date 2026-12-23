---
name: correct-recurring-mistakes
description: >
  Mine recurring fix, revert, and review mistake classes from Git history and
  encode durable structural prevention at the highest enforcing level instead
  of adding prose. Use when the same defect class occurs two or more times or
  when auditing recurring CI, schema, skill-template, or roadmap regressions.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Correct recurring mistakes

Inherits `../SKILL.md`. Turn repeated engineering mistakes into executable
checks rather than accumulating prose reminders.

## Wrap deterministic mining and proof commands

1. Cluster recurring defect classes (`>= 2` occurrences) from repository
   history:

   ```bash
   litai skills mine-mistakes --project . --min-occurrences 2
   ```

2. Run current structural enforcers and verify historical pre-fix failure
   proofs:

   ```bash
   litai skills check-enforcers --project .
   litai skills check-enforcers --project . --prove-history
   ```

## Enforce at the highest structural level

Choose the highest level that eliminates the recurring defect class:

1. `architecture` — make the invalid state unrepresentable or remove the
   duplicated source of truth.
2. `types_lint_ci` — enforce statically via types, AST/schema/template checks,
   or CI policy gates.
3. `behavior_test` — add a fast deterministic regression test that fails when
   the invariant regresses.
4. `prose_last` — permitted only when levels 1–3 are genuinely infeasible;
   record an explicit `higher_level_infeasible_reason` in the rule-to-enforcer
   table.

## Mandatory historical proof and table maintenance

- Every new enforcer must fail on at least one real historical pre-fix commit
  (or minimal faithful fixture when history is unavailable) and pass on `HEAD`.
- Update the maintained rule-to-enforcer table (`verification/recurring-mistake-enforcers.json`)
  in the same change.
- Never replace an existing executable check with prose, and never weaken
  fail-closed validation, security, or custody boundaries.
- This skill never enters a generation prompt.
