---
name: rails-structural-analysis
description: Detect structural code problems that line-based linters miss — Flay for AST duplication (the copy-paste tripwire), Reek for OO design smells (Feature Envy, Long Parameter List, Data Clump), Flog for ABC complexity pain, unified through RubyCritic with branch-delta CI gating. Use when detecting duplicated code blocks, object-oriented smells, unreadable method complexity, or setting up structural analysis in a Rails project's CI.
license: MIT
---

# Rails Structural Analysis

## Purpose

Detect the structural problems that RuboCop's line-based metrics miss:
identical code blocks with renamed variables (Flay), object-oriented
design smells (Reek), and methods that are technically short but
unreadably complex (Flog). RubyCritic unifies all three with a CI mode
that fails when a branch makes code worse.

## Activate when

- an AI-authored change introduces duplicated code blocks
- an OO design smell degrades maintainability (Feature Envy, Data Clump)
- a method's complexity makes it hard to reason about even at short length
- a consuming project's CI needs structural analysis with branch-delta gating

## The three tools and their AI failure modes

| Tool | What it detects | AI failure mode targeted |
|---|---|---|
| **Flay** | Structural duplication via Ruby AST comparison — flags identical code blocks even when variable names differ | GitClear's +81% rise in duplicated code blocks; agents copy-paste instead of refactoring |
| **Reek** | OO design smells: Feature Envy, Long Parameter List, Data Clump, Utility Function, Too Many Statements | AI-generated code that puts behavior in the wrong object or passes too much context |
| **Flog** | ABC complexity pain scoring — weighted assignment, branch, call density | AI methods that pass RuboCop's line limit but are logically convoluted |

## RubyCritic: the CI unifier

Standalone Flay, Reek, and Flog exit codes are not standardized for
branch-delta CI gating. RubyCritic unifies all three:

```bash
bundle exec rubycritic --mode-ci --branch origin/main --maximum-decrease 0 --no-browser
```

This respects `.reek.yml` configuration, tracks git churn, and fails any
branch that reduces code quality — the same zero-regression pattern as
the `.rubocop_todo.yml` ratchet in the `rails-quality-gate` skill.

## Rails-friendly Reek configuration

A `.reek.yml` that avoids false positives on Rails conventions:

```yaml
# .reek.yml
detectors:
  IrresponsibleModule:
    enabled: false
  InstanceVariableAssumption:
    exclude:
      - "app/controllers/**/*"
      - "app/views/**/*"
  UtilityFunction:
    exclude:
      - "app/helpers/**/*"
directories:
  "db/migrate":
    IrresponsibleModule:
      enabled: false
```

Use `reek -t` to generate a legacy todo baseline, then shrink it like
`.rubocop_todo.yml`.

## Flog interpretation

Flog scores ABC pain (assignments, branches, calls) per method. Run with
`--methods-only --continue` to skip DSL declarations like `before_action`
and `has_many`. Interpret scores as tripwires, not quotas:

- **0–10**: comfortable; the method reads linearly
- **10–25**: acceptable for complex domain logic; verify naming clarity
- **25+**: pain; the method is doing too much — extract a concept

## Advisory vs blocking

Structural findings are advisory by default — they flag *candidates* for
refactoring, not automatic failures. Blocking applies when:
- the same duplicated block appears 3+ times (the rule of three)
- a smell crosses an architectural boundary (combine with
  `rails-executable-architecture`)
- RubyCritic's `--maximum-decrease 0` CI gate fires on a branch delta

## Repository inspection

Before adding structural analysis to a project:
- does `.reek.yml` exist? Is it Rails-friendly?
- does the Gemfile include rubycritic, or standalone flay/reek/flog?
- does CI run any structural analysis step?
- what is the current Flog pain distribution? (score the top 10 offenders)

## Agent review checklist

- [ ] Flay runs on changed files (or RubyCritic runs in CI)
- [ ] `.reek.yml` is Rails-friendly (no false positives on controllers/helpers)
- [ ] Flog `--methods-only` skips DSL declarations
- [ ] Duplicated business knowledge is deduplicated; coincidental similarity waits
- [ ] The CI branch-delta check (`--maximum-decrease 0`) is wired

## Verification

- `ruby scripts/validate_skills.rb` passes
- The consuming project's `bundle exec rubycritic --mode-ci` exits 0 on a
  clean branch and exits 2 when a branch introduces duplication

## Source foundation

- GitClear 2026: +81% rise in duplicated code blocks; agents are ~5x more
  likely to copy-paste than refactor in 2026.
- CodeRabbit December 2025: over 3x more readability issues in AI PRs.
- RubyCritic documentation: unifies Flay, Reek, Flog with quality reporting.

## Failure modes and avoidance

- **Coinidental deduplication**: merging code that looks alike but serves
  different business rules creates the wrong abstraction. Avoided by
  distinguishing authoritative duplication from coincidental similarity.
- **Reek false positives on Rails**: controller instance variables and
  helper utility functions are Rails conventions, not smells. Avoided by
  the Rails-friendly `.reek.yml` above.
- **Flog quota abuse**: chopping a linear method into fragments to game
  the score. Avoided by treating Flog as a tripwire, not a hard limit.

## References

- [Rails Reek configuration](references/rails-reek-config.md) — a
  complete `.reek.yml` template with Rails exclusions and detector tuning.
