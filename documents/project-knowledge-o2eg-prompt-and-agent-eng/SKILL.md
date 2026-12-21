---
name: project-knowledge
description: Extract a reusable project convention, synchronize specifications and generated documentation, or verify that the published commands actually work.
---

# Project knowledge

## Purpose

Make a verified engineering decision easy for the next contributor to find, apply and check.

## When to use

Use this when a review comment keeps recurring, a new screen should follow a UI pattern, a command changes or the documentation and implementation disagree.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and scoped `AGENTS.md` or `AGENTS.MD`, the relevant `S.md` brief, `README.md` and local skills. Locate the task in `md_specs/`, decisions in `docs/decisions/`, run evidence in `md_protocols/` and findings in `md_reviews/`. Use the project's equivalents where available. Match the documents to their intended versions.

## When to ask before acting

If approved examples disagree or a proposed convention would change compatibility, check the versioned decisions first. If the intended behavior is still unclear, ask before updating rules or user guidance. For example, “The specification promises CSV by default, but the new build emits JSON. Was the default changed intentionally?” Preserve both observations and continue checking unrelated examples.

## Procedure

1. Before implementation, separate agreed behavior, proposed solutions and compatibility requirements. For a documentation correction, determine which behavior the project promised before changing the guide.
2. To derive a convention, compare successful implementations and a credible exception. Identify the property that prevents a real failure. For example, CSV and PDF exporters may use different storage while both keep incomplete files private.
3. Choose one authoritative home for each fact. Link to it from the other entry points.

| Information | Where it belongs |
| --- | --- |
| Promised behavior or rationale | Specification or decision record |
| Durable instruction for a scoped task | Closest applicable project rules |
| Procedure requiring judgment | A discoverable `SKILL.md` with triggers and checks |
| Repeated deterministic operation | Shared code, a command or a CI check |
| Verified usage and supported versions | User documentation and examples |

4. When edits are requested, update affected references together. For generated documentation, trace the published page to its source, edit that source and rebuild. Verify the rendered version. Update architecture diagrams when boundaries move. Preserve historical observations, link to retests and label planned features by version.
5. Test the rule against an example outside the original set. Could a third exporter stream to private storage while keeping the previous report available after an interrupted write?

## Verification

Extract the exact marked examples from the documentation. Review the commands against permitted operations before running them on synthetic data in isolation. Compare actual output with the contract. To test the checker, change one documented argument in a disposable copy. Confirm the CI check detects that specific error, then restore the example and rerun. Flag an empty selection.

For UI conventions, compare the approved and new dialogs in initial, busy and error states. Exercise keyboard actions as well as appearance.

## Common failure modes

- Copying a legacy workaround into project rules spreads it to new features.
- Updating the guide to match a regression can silently change the contract.
- A correct command hardcoded in the test can hide a typo in the published instructions.

## Stop conditions

Stop once a contributor can discover the rule and detect a violation. If examples conflict with the specification, report the discrepancy and the decision needed before declaring a new convention.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Give the rule, scope, rationale, supporting examples, exception, authoritative path and verification result. Distinguish proposed updates from completed edits.

## Related textbook sections

- [Finding good implementations](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-rule-examples)
- [Choosing a rule, a skill or a check](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-rule-adoption)
- [When to update documentation](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-docs-timing)
- [Which documentation checks belong in CI](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-docs-rules)
- [Checking dialog consistency](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-ui-review)
