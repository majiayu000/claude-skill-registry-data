---
name: rails-design-decision
description: Classify a Rails task into S0-S3 scope tiers and produce the right design artifact for each — S0 trivial fixes need no report, S1 localized changes need a 5-line plan, S2 cross-domain/schema/auth changes need a full Implementation Design Decision (IDD) report with rejected alternatives, S3 architectural changes need IDD plus ADR plus ArchSpec update. Use when deciding whether a change needs upfront design review, producing an IDD report, or resolving mixed-architecture ambiguity with deterministic tie-breaking rules.
license: MIT
---

# Rails Design Decision

## Purpose

Give an agent a deterministic way to decide **how much design process a
change needs** before writing code. Scope tiers prevent two failure modes:
over-engineering trivial fixes with heavyweight reports, and
under-reviewing architectural changes that need explicit sign-off.

## Activate when

- a task's blast radius is unclear (is this a quick fix or a design change?)
- a change crosses domain boundaries, touches schema/auth, or adds a gem
- a mixed-architecture repository gives conflicting guidance
- a design decision needs a recorded rejected-alternatives rationale

## S0–S3 scope tiers

| Tier | Trigger criteria | Required artifact | Human sign-off |
|---|---|---|---|
| **S0** | Trivial: <30 LOC, 1–2 files, no schema/route/auth/dependency changes | None (inline reuse-check note in the PR) | No |
| **S1** | Localized: ≤5 files, single domain, follows established local architecture, no new tables or gems | 5-line plan in the task log noting reused symbols and behavioral test plan | No (async PR review) |
| **S2** | Cross-domain: ≥2 domain models, adds migrations/indexes, alters auth/payment logic, adds a gem, or modifies external API contracts | **Full IDD report** | Yes (capped at 2 agent revision cycles) |
| **S3** | Architectural: introduces a new `app/<layer>/` directory, new Packwerk pack or engine, new typing boundary, or supersedes an existing ADR | **IDD + immutable ADR + ArchSpec update** | Yes (Architect/CODEOWNERS approval) |

## The Implementation Design Decision (IDD) report

Required for S2 and S3 before implementation begins:

```markdown
# IDD-<TICKET>: <Short Imperative Title>
**Scope Tier:** S2 | S3
**Architecture Classification:** Vanilla Rails | Layered | Custom | Mixed (Tie-breaker #N)

## 1. Problem, Acceptance Criteria, Non-Goals
## 2. Reuse-First Investigation Inventory
   - Existing code extended (model#method, concern, gem — via LSP/search)
   - Why new files are required (if any)
## 3. Design and Rejected Alternatives
   - Chosen approach (data flow, ownership, error surfacing)
   - Rejected Alternative A + concrete reason
   - Rejected Alternative B + concrete reason
## 4. Risk, Data, and Safeguard Checklist
   - Schema/migration safety (reversible? strong_migrations compliant?)
   - Performance/IO (eager-loading, indexes, batching)
   - Safeguards preserved (auth, transactions, idempotency, rate limits)
## 5. Verification Plan
   - Mechanical gates: bin/rails-quality-gate --mode=pr
   - Behavioral tests (exact request/system specs proving happy + edge cases)
```

Only pause for human approval when a consequential design choice cannot
be resolved from existing code, conventions, or ADRs.

## Deterministic tie-breaking for mixed architectures

When a repository (or subdomain) is Mixed/Inconsistent, apply these rules
in strict priority order:

1. **Explicit executable governance wins**: an accepted ADR in `docs/adr/`,
   an active `Archspec.rb` constraint, or a `package.yml` boundary
   overrides historical directory counts.
2. **Recent-strata precedence**: inspect git history (last 6–12 months)
   in actively maintained areas; follow reviewed modern conventions, not
   calcified legacy untouched for over a year.
3. **Local bounded-context consistency**: inside an engine, pack, or
   subsystem, conform to that boundary's internal conventions.
4. **Vanilla Rails least-power default**: if signals remain tied with no
   governing ADR, default to a cohesive method on the owning domain model.
   Introducing a new top-level `app/<layer>/` directory or architectural gem
   is prohibited without a human-approved ADR.

## Two-cycle revision cap

An agent may revise its IDD report at most **two times** in response to
automated feedback. After two revisions, unresolved design questions
escalate to a human decision — the agent does not keep iterating on a
design that feedback cannot settle.

## Repository inspection

Before classifying a task's scope tier:
- how many files will this change touch? (S0: 1–2, S1: ≤5, S2+: unbounded)
- does it add a migration, alter auth, or cross domain boundaries?
- does the repository have ADRs, ArchSpec rules, or package boundaries
  that govern the target area?
- what does recent git history show for the target subdomain's conventions?

## Agent review checklist

- [ ] Scope tier assigned before implementation begins
- [ ] S2/S3 changes have an approved IDD report
- [ ] Rejected alternatives are concrete (not vague "considered and dismissed")
- [ ] Tie-breaking rules applied for mixed-architecture repositories
- [ ] Design revision cycles did not exceed two before human sign-off

## Verification

- `ruby scripts/validate_skills.rb` passes
- S0/S1 changes proceed without an IDD report (not blocked by process)
- S2/S3 changes are blocked until an IDD report is approved

## Source foundation

- Compound Engineering Loop (Kieran Klaassen, Every): ~70% of effort in
  planning; spec-driven upfront planning eliminates requirements drift.
- Zhang et al. 2026 (arXiv:2604.11088): state-dependent process rules
  ("if X, do Y") outperform state-independent architecture prose.

## Failure modes and avoidance

- **Report fatigue**: requiring a full IDD on every one-line fix. Avoided
  by the S0 tier's explicit "None" artifact requirement.
- **Tier inflation**: agents classify everything as S0 to skip review.
  Avoided by the S2 trigger criteria being objective (file count, schema
  change, auth involvement), not subjective.
- **Tie-breaker abuse**: an agent invents a "local convention" to justify
  a preferred pattern. Avoided by rule 4's least-power default.

## References

- [IDD report template](references/idd-report-template.md) — the full
  markdown template an agent fills out for S2/S3 tasks.
