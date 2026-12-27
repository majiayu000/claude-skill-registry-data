---
name: simplicity
description: >-
  Removes unjustified machinery when asked "remove an unused dispatcher", "drop a fixed-path registry", or "justify a plugin framework". Not for mapping interaction burden (see complexity-interacting-complexity), reading flow alone (see readability), or designing a needed extension contract (see extendability).
---

# Simplicity

## Definition and scope

Simplicity means avoiding unnecessary concepts and mechanisms for a stated
purpose. Identify which requirements justify each mechanism before choosing
a less elaborate design. Separate removing avoidable machinery from analyzing
interaction burden (`complexity-interacting-complexity`) and improving reading
flow without changing design mechanisms (`readability`).

## Use when / Don't use when

- Apply when a fixed requirement is implemented through registries, lifecycle
  hooks, or indirection that serves no accepted current obligation.
- Bound the supported purpose before deciding that an abstraction is unnecessary.
- Route mapping difficult flag or callback interactions to
  `complexity-interacting-complexity`.
- Route clearer naming or source organization alone to `readability`.
- Route introducing a necessary extension contract to `extendability`;
  this skill does not presume that all extensibility is waste.

## Workflow

1. Clarify: Confirm this is the right skill first: if the request does not settle
   "Is the goal removing unnecessary mechanisms, reducing interaction burden, or
   making the text easier to follow?", then Ask the user that question and, if the
   answer names a sibling in Use when / Don't use when, hand off to that skill.
   Read supported-feature docs, call sites, configuration, extension
   registrations, tests, and architecture decisions before proposing removal.
   Identify actual consumers of each candidate mechanism.
   If a mechanism's purpose is unknown, then Ask the user whether it satisfies
   a required variation or lifecycle obligation before calling it unnecessary.

2. Specify: Record retained requirements, candidate mechanisms, the obligations
   they serve, permitted removals, and preserved behavior.
   If no reduction target exists, then propose a labeled illustrative default:
   remove only mechanisms with no identified required role in the fixed path,
   preserving its contract; confirm with the user/stakeholder.
   State every assumption and proposed default to the user before building; ask at most
   three questions, about the supported purpose, external consumers, and accepted
   future obligations, and stop for the user's reply only when a decision goes
   beyond the smallest version.

3. Design/Implement: Read [removal decisions](./references/design-guide.md)
   when replacing unjustified registries, lifecycle layers, or duplicate paths.
   If the fixed path needs no runtime selection, then consider a direct call
   rather than preserving an unused selection framework.
   If removal destroys a required extension or lifecycle effect, then keep that
   mechanism or propose a different reduction with the obligation intact.
   Build the smallest version that meets the request; list larger extensions as offers
   and add them only with the user's yes.

4. Verify: Compare retained contract cases before/after and inspect the removed
   mechanisms' consumers and effects.
   If a shorter implementation drops an accepted result or refusal, then reject
   that candidate regardless of its smaller source footprint.

5. Report: Return the requirement-to-mechanism ledger, justified removals,
   preserved behavior, and intentionally unsupported variations.
   If only mechanism count changed, then report that structural observation
   without claiming measured comprehension, performance, or maintenance savings.

## Specification patterns

- **Purpose fit:** For `{fixed_supported_purpose}`, `{path}` shall satisfy
  `{retained_contract}` without `{unjustified_mechanism}`, verified by
  `{consumer_ledger_and_behavior_comparison}`.
- **Removal boundary:** Removing `{candidate_layer}` shall preserve
  `{results_refusals_and_lifecycle_effects}` for `{supported_cases}`,
  checked by `{before_after_contract_evidence}`.

Use the illustrative requirement-led removal proposal in Specify when no number
is supplied; confirm with the user/stakeholder before discarding an obligation.

## Rules of thumb

- Remove a selection mechanism only when the supported purpose does not require
  selecting among alternatives; a currently unused hook can still have an accepted role.
- Do not keep a registry solely to anticipate unspecified future variants;
  distinguish an accepted extension obligation from speculation before retaining it.
- Count a mechanism as removed only when it leaves the executed path; a renamed
  wrapper or facade that still calls lookup or factory fails the removal objective
  even with identical output.
- Treat a documented registration API or extension point as a consumer even with
  zero in-repository registrations; confirm with its owner before removing it.

## Verification

Use requirement-to-mechanism review, consumer search, and retained contract
cases: required output, unsupported-input refusal, and lifecycle/writer effects. Inspect registrations and external callers as well as
the most common entrypoint.
Retain original inputs, output artifacts, refused cases, and lifecycle effects.
Check required initialization and cleanup independently of the removed wrapper.
Record unanswered ownership or consumer questions rather than treating absence
of evidence as permission to remove a supported feature.
Distinguish actual deleted mechanisms from renamed wrappers.
Use source size and mechanism counts as descriptive evidence only.

## Done checklist

- [ ] Bound the supported purpose and accepted variations.
- [ ] Map candidate mechanisms to actual required obligations.
- [ ] Inspect registrations and consumers outside the main path.
- [ ] Confirm removals that change an exposed extension surface.
- [ ] Compare supported outputs and refusal behavior.
- [ ] Check preserved lifecycle effects independently of wrappers.
- [ ] Report structural reduction without unmeasured benefit claims.

## Failure modes

- Calling an abstraction unnecessary without checking its consumers.
- Removing required behavior to achieve a smaller implementation.
- Replacing an unused framework with a facade around the same framework.
- Retaining hypothetical extension machinery without a confirmed obligation.

## References

- Read [removal decisions](./references/design-guide.md) when deciding which
  mechanisms lack a role in the accepted purpose.
- Read [fixed-export example](./references/worked-example.md) when comparing a
  direct path with a registry that has no required selection role.
