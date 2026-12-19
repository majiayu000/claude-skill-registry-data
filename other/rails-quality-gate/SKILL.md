---
name: rails-quality-gate
description: Establish a single deterministic verification entrypoint in a Rails project — one command (bin/rails-quality-gate or equivalent) that every host invokes identically, with RuboCop cop families selected for documented AI failure modes (error-masking, validation bypass, query efficiency, complexity ceilings), ratcheted .rubocop_todo.yml baselines that only shrink, Brakeman and bundler-audit zero-regression gating, and exit codes agents can act on. Use when setting up a lint gate, CI gate, verification entrypoint, RuboCop baseline, or ratchet for a Rails project.
license: MIT
---

# Rails Quality Gate

## Purpose

Guide an agent to establish a **single deterministic verification entrypoint**
in a consuming Rails project — one command that every host (Claude Code,
Cursor, Codex, OpenCode, git hooks, CI) invokes identically. The gate wraps
RuboCop, Brakeman, bundler-audit, and the test suite behind one script with
mode flags, standardized exit codes, and a ratcheted baseline so legacy code
does not block delivery while all new code meets the standard immediately.

## Activate when

- a Rails project needs a unified lint/CI/verification gate
- an agent's quality checks differ between hosts (one runs RuboCop, another
  skips it, CI runs a different subset)
- legacy RuboCop offenses block turning on strict enforcement
- agent hooks need actionable exit codes, not just pass/fail
- a ratcheted baseline is needed so `.rubocop_todo.yml` can only shrink

## The one-gate rule

Every verification path — git pre-commit, CI pull-request check, agent
PostToolUse hook, human manual run — invokes the **same command** with the
**same rules**. Duplicating lint logic across host configs is the primary
drift vector. The gate script is the only component that knows which tools
to run and with what flags.

## Exit-code standardization

The gate must standardize exit codes so agent hooks can act on them.
Exit code 0 means all gates passed; exit code 2 means a policy violation with
actionable details on stderr; exit code 1 means an environment malfunction.

| Exit code | Meaning | Agent action |
|---|---|---|
| `0` | All gates passed; zero regressions above the ratcheted baseline | Proceed |
| `2` | Policy or quality violation; actionable details on stderr | Fix the violations, then re-run |
| `1` | Environment malfunction (missing gems, invalid arguments) | Fix the environment, do not treat as a code offense |

RuboCop's native exit code `1` (offenses found) is **insufficient for agent
hooks**: it conflates style violations with infrastructure errors, and agents
treat exit 1 as advisory rather than blocking. The gate script must re-map
RuboCop's exit 1 to exit 2 (policy violation) so agent PostToolUse hooks
force the agent to fix violations before proceeding.

## AI-failure-mode-targeted RuboCop cop families

Configure RuboCop with cop families that target documented AI coding-agent
failure modes. Reference the `rubocop` skill for plugin loading mechanics and
the full extension ecosystem; this skill selects the cops.

| Cop family | AI failure mode targeted | Cops |
|---|---|---|
| Error-masking | Broad `rescue StandardError` that swallows failures and returns nil | `Lint/SuppressedException`, `Style/RescueStandardError`, `Lint/RescueException` |
| Validation bypass | `update_all`, `update_columns`, `save(validate: false)` skipping invariants | `Rails/SkipsModelValidations`, `Rails/SaveBang` |
| Query efficiency | N+1 queries, unbatched `.each` over relations, missing `pluck` | `Rails/FindEach`, `Rails/Pluck`, `Rails/WhereExists` |
| Complexity ceilings | Oversized methods and classes that exceed working-memory capacity | `Metrics/AbcSize` (≤17), `Metrics/MethodLength` (≤10), `Metrics/ClassLength` (≤100), `Metrics/CyclomaticComplexity` (≤7) |
| Test assertion presence | Tests that run but assert nothing, giving false confidence | `Minitest/NoAssertions` or `RSpec/NoExpectationExample` |

Enable `Style/DisableCopsWithinSourceCodeDirective` with `AllowWithReason:
true` so agents cannot insert `# rubocop:disable` without an inline `--`
justification. Cap edit-loop output with `--max-offenses-per-cop=10` so agent
hooks are not flooded.

## Ratcheted baseline methodology

A mature Rails monolith cannot enable strict static rules overnight without
blocking delivery. The ratcheted baseline solves this:

1. **Snapshot** legacy violations into `.rubocop_todo.yml` once, so CI starts
   green.
2. **Enforce** full standards on all new and modified code immediately — the
   baseline only excuses files listed in it, and only for the cops listed.
3. **Shrink only**: the baseline file must never grow. A pull request that
   adds lines to `.rubocop_todo.yml` is a policy violation, not a fix. The
   CI gate must check that the baseline diff is non-positive:

   ```bash
   # Reject any PR that grows .rubocop_todo.yml
   added=$(git diff origin/main...HEAD -- .rubocop_todo.yml | grep -c '^+[^+]')
   removed=$(git diff origin/main...HEAD -- .rubocop_todo.yml | grep -c '^-[^-]')
   if [ "$added" -gt "$removed" ]; then
     echo "BLOCKED: .rubocop_todo.yml grew. Fix new violations instead." >&2
     exit 2
   fi
   ```

4. **Burn down incrementally**: budget sprint capacity for reducing the
   baseline file, and treat its line count as a structural quality metric.

## Brakeman and bundler-audit

The gate integrates security scanning with the same zero-regression approach.
Reference the `rails-security` skills for
Brakeman's Rails-specific vulnerability categories and bundler-audit's
dependency-advisory database; this skill covers the integration pattern.

- **Brakeman**: run whole-application dataflow analysis, not per-file. Use
  `--exit-on-warn --compare config/brakeman.baseline.json` so the gate fails
  only on *new* warnings introduced by the current PR, enabling immediate
  adoption on legacy apps.
- **bundler-audit**: part of the pack's security scanners
  (`agentic-rails-pack#commands.security`); run it with `--update` to catch
  vulnerable Gemfile.lock entries and insecure gem sources.

## Gate script modes

The gate script accepts mode flags so the fast edit loop and the full
verification use the same rules:

- `--mode=edit`: fast per-edit check for agent PostToolUse hooks (<2s);
  RuboCop autocorrect + remaining-offense check on changed files only.
- `--mode=staged`: git pre-commit check (<10s); RuboCop on staged files.
- `--mode=pr`: full deterministic verification; RuboCop (full), Brakeman,
  bundler-audit, test suite, and baseline-ratchet check.

A reference gate script template lives in
[references/gate-script-template.md](references/gate-script-template.md).

## Wiring into hosts and CI

Treat CI as the **authoritative gate** — it runs identically regardless of
which host produced the commit. Host-native hooks (Claude Code PostToolUse,
Cursor hooks, OpenCode plugins) are fast feedback loops that call the same
gate script; they never duplicate lint logic. Git pre-commit hooks (via
Lefthook, Husky, or plain git hooks) provide the same enforcement for human
commits.

## Verification

- `ruby scripts/validate_skills.rb` passes (the skill itself is well-formed)
- The consuming project's `bin/rails-quality-gate --mode=pr` exits 0
- A deliberately introduced error-masking `rescue` fails the gate (exit 2)
- A PR that grows `.rubocop_todo.yml` is blocked by CI

## Source foundation

- GitClear 2026 telemetry: 47% rise in error-masking, 35% drop in cross-file
  function connectivity, 81% rise in duplicated code blocks in AI-authored
  changes.
- CodeRabbit December 2025 audit: ~8x more excessive I/O operations, ~2x
  more error-handling gaps in AI-coauthored PRs.
- Zhang et al. 2026 (arXiv:2604.11088): negative constraints outperform
  positive directives by 10.4 percentage points in agent instruction files.
- Ousterhout, *A Philosophy of Software Design*: deep modules over shallow
  fragmentation; complexity ceilings as working-memory guardrails.

## Failure modes and avoidance

- **Baseline abuse**: an agent "fixes" violations by adding them to
  `.rubocop_todo.yml`. Avoided by the shrink-only CI check.
- **Exit-code conflation**: RuboCop's exit 1 is treated as advisory by agent
  hosts. Avoided by the gate script re-mapping to exit 2.
- **Gate drift**: different hosts run different lint subsets. Avoided by the
  one-gate rule — every host calls the same script.
- **Per-file Brakeman**: security scanning restricted to changed files misses
  whole-app dataflow. Avoided by running Brakeman whole-application with a
  compare baseline.

## Repository inspection

Before establishing the gate, inspect the consuming project:
- does `bin/rails-quality-gate` or an equivalent gate script already exist?
- what does `.rubocop.yml` enable today, and is there a `.rubocop_todo.yml`?
- is Brakeman configured (`config/brakeman.ignore`, baselines)?
- is bundler-audit present in the Gemfile?
- which test framework runs (Minitest or RSpec)?
- does CI already run a lint step, and with what subset?

Do not duplicate an existing gate; extend the one that exists.

## Agent review checklist

- [ ] Every host path (hooks, CI, manual) invokes the same gate script
- [ ] Exit codes are 0/2/1 with the meanings documented above
- [ ] `.rubocop_todo.yml` shrink-only check is wired into CI
- [ ] `Lint/SuppressedException` and `Rails/SkipsModelValidations` are enabled
- [ ] Brakeman runs whole-application, not per-file
- [ ] The test suite runs as part of the `pr`/`ci` mode
- [ ] No lint logic is duplicated across host configs

## References

- [Gate script template](references/gate-script-template.md) — a Bash
  template the consuming project adapts for its own gate entrypoint.
