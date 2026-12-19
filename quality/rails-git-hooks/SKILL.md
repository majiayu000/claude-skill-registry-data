---
name: rails-git-hooks
description: Configure git hooks (Lefthook pre-commit and pre-push) so humans and agents execute identical quality checks, plus strong_migrations for zero-downtime migration safety and Bullet/strict_loading for N+1 query detection. Use when setting up git hooks for a Rails project, adding migration safety checks, or wiring N+1 detection into development and test.
license: MIT
---

# Rails Git Hooks

## Purpose

Make human commits and agent commits execute the **same quality checks**
through git hooks. Pre-commit runs the staged-mode gate (fast); pre-push
runs the full pr-mode gate (authoritative). `strong_migrations` and
`Bullet` are the named verification tools the gate invokes for migration
safety and N+1 detection.

## Activate when

- a consuming project needs git hooks that match the CI gate
- a migration needs zero-downtime safety verification
- N+1 queries need detection in development and test

## Lefthook configuration

Lefthook runs hook jobs in parallel with explicit glob filtering:

```yaml
# lefthook.yml
pre-commit:
  parallel: true
  jobs:
    - name: audit-agent-configs
      run: bin/audit-agent-configs {staged_files}
    - name: quality-gate-staged
      glob: "*.{rb,rake,erb}"
      exclude:
        - "db/schema.rb"
      run: bin/rails-quality-gate --mode=staged --files {staged_files}

pre-push:
  jobs:
    - name: quality-gate-pr
      run: bin/rails-quality-gate --mode=pr --base=origin/main
```

Install with `bundle exec lefthook install` during `bin/setup`.

## strong_migrations

`strong_migrations` blocks dangerous migration operations that would
cause downtime on live tables:

- removing a column (ActiveRecord keeps reading it until code deploys)
- changing a column type (table rewrite locks)
- adding an index non-concurrently (locks writes)
- renaming a column (old code keeps using the old name)
- adding a reference without a default (table scan)

```ruby
# config/initializers/strong_migrations.rb
StrongMigrations.start_after = 20260101000000
StrongMigrations.safe_by_default = true
```

The zero-downtime pattern for dangerous operations is **expand-contract**:
add the new structure (safe), deploy code that uses it, then remove the
old structure in a later migration. See the `rails-database-engineering`
skill for the full expand-contract contract.

## Bullet and strict_loading

`Bullet` detects N+1 queries in development and test:

```ruby
# config/environments/development.rb
config.after_initialize do
  Bullet.enable = true
  Bullet.bullet_logger = true
  Bullet.raise = true  # fail the request in development
end
```

For production enforcement, use Rails 7+'s `strict_loading!` on relations
where lazy loading is a defect:

```ruby
Project.includes(:tasks).strict_loading!.find(params[:id])
```

## Repository inspection

Before adding hooks:
- does `lefthook.yml` or `.git/hooks/` have existing configuration?
- does the Gemfile include `lefthook`, `strong_migrations`, or `bullet`?
- are dangerous migration patterns already blocked in CI?

## Agent review checklist

- [ ] Pre-commit hooks invoke the gate's staged mode
- [ ] Pre-push hooks invoke the gate's pr mode
- [ ] strong_migrations blocks dangerous operations with expand-contract guidance
- [ ] Bullet or strict_loading is active in development for new endpoints
- [ ] Hook configuration is under CODEOWNERS review

## Verification

- `ruby scripts/validate_skills.rb` passes
- `bundle exec lefthook run pre-commit` executes the gate on staged files
- A dangerous migration (e.g., `remove_column`) is blocked by strong_migrations

## Source foundation

- strong_migrations gem: documents the expand-contract pattern and the
  specific dangerous operations it blocks.
- Bullet gem: N+1 detection with development/test modes and raise option.
- Rails 7+ `strict_loading!`: lazy-loading enforcement at the relation level.

## Failure modes and avoidance

- **Hook bypass**: a developer commits with `--no-verify`. Avoided by CI
  running the same gate as the authoritative backstop.
- **strong_migrations over-blocking**: safe operations flagged as dangerous.
  Avoided by `StrongMigrations.safe_by_default = true` which auto-suggests
  the safe alternative.
- **Bullet false positives**: batch-loading in loops flagged as N+1.
  Avoided by tuning `Bullet.n_plus_one_threshold`.

## References

- [Lefthook + verification tools](references/lefthook-config.md) — the
  complete lefthook.yml with strong_migrations and Bullet wiring.
