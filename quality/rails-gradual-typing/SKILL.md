---
name: rails-gradual-typing
description: Apply selective static typing to high-blast-radius Rails seams — Sorbet (inline sig blocks, Tapioca RBI generation, typed strict magic comments) or RBS+Steep (separate .rbs signature files, rbs_rails for ActiveRecord) — targeting payments, auth boundaries, Packwerk public APIs, and extracted gems, not blanket monolith coverage. Use when adding type signatures to Rails, choosing between Sorbet and RBS, or typing a specific seam.
license: MIT
---

# Rails Gradual Typing

## Purpose

Apply static typing **selectively** to the seams where defect blast radius
is highest — payments, authentication boundaries, Packwerk public APIs, and
extracted internal gems. Blanket typing on an ActiveRecord monolith creates
maintenance friction from metaprogramming; selective seam typing captures
the safety benefit without the cost.

## Activate when

- a payment, auth, or public-API boundary needs compile-time type safety
- an AI-generated change introduces silent nil crashes or interface drift
- a Packwerk pack's public API needs visible argument types
- a team is choosing between Sorbet and RBS+Steep

## The selective-seam principle

Type only the boundaries where a type error is a production incident:

```text
DO type:     payments/billing, auth boundaries, Packwerk public APIs,
             extracted gems, money arithmetic, order execution
DO NOT type: views, controllers (Rails conventions are already typed),
             migrations, seeds, test factories
```

## Sorbet vs RBS+Steep

| Criterion | Sorbet (`srb tc` + Tapioca) | RBS + Steep (`steep check` + `rbs_rails`) |
|---|---|---|
| **Signature storage** | Inline `sig { ... }` blocks in `.rb` files | Separate `.rbs` files under `sig/` (`.rb` files stay clean) |
| **Gradual adoption** | Per-file `# typed: false/true/strict` magic comments | Directory-by-directory targeting in `Steepfile` |
| **Runtime checks** | Built-in (`T.must`, `T.cast`, optional runtime validation) | Static verification only (wrong runtime types do not raise) |
| **Rails metaprogramming** | Mature via `bin/tapioca dsl` (Stripe, Shopify production track record) | Supported via `rbs_rails` but rougher edges |
| **Best for** | Rails monolith seams (payments, auth, pack APIs) | Shared Ruby gems and libraries prioritizing clean `.rb` source |

**Default for Rails monolith seams**: Sorbet — inline signatures sit in
the same file the agent reads and edits, reducing signature drift.

**Default for shared gems**: RBS+Steep — keeps gem source clean and uses
Ruby's core signature format.

## Sorbet quickstart for a seam

```ruby
# typed: strict
# app/models/concerns/money_arithmetic.rb

sig { params(cents: Integer, currency: String).returns(Money) }
def self.from_cents(cents, currency)
  Money.new(amount: cents, currency: currency)
end
```

Generate RBIs for Rails metaprogramming:

```bash
bundle exec tapioca init   # first time
bundle exec tapioca dsl    # regenerate after adding gems
bundle exec srb tc         # typecheck
```

## Repository inspection

Before adding types to a seam:
- does `sorbet/config` or `Steepfile` already exist?
- which directories are already `# typed: strict`?
- does the Gemfile include sorbet-static, tapioca, or steep?
- what are the highest-defect-rate files in the target seam?

## Agent review checklist

- [ ] Typing is applied selectively to the identified seam, not blanket
- [ ] Tapioca RBIs are regenerated after gem changes
- [ ] `srb tc` or `steep check` is wired into the quality gate's `pr` mode
- [ ] `# typed: strict` is applied to new seam files immediately

## Verification

- `ruby scripts/validate_skills.rb` passes
- The consuming project's `bundle exec srb tc` (or `steep check`) exits 0

## Source foundation

- Sorbet production track record at Stripe and Shopify.
- rbs_rails and the Ruby signature standard for clean-source typing.
- The Evidence-First policy: "avoid blanket static typing across an
  entire ActiveRecord codebase."

## Failure modes and avoidance

- **Blanket typing attempt**: trying to type the whole monolith at once.
  Avoided by the selective-seam principle and the DO/DO NOT list above.
- **RBI drift**: gem updates invalidate generated RBIs. Avoided by running
  `tapioca dsl` in the CI setup step.
- **Runtime trust**: RBS+Steep does not enforce types at runtime. Avoided
  by using Sorbet for seams where runtime checks matter.

## References

- [Sorbet seam setup](references/sorbet-seam-setup.md) — step-by-step
  Tapioca and `# typed: strict` configuration for a Rails seam.
