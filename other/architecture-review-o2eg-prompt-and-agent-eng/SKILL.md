---
name: architecture-review
description: Review a change for duplicated behavior, conflicting sources of truth, broken module boundaries, compatibility risks or abstractions that add maintenance cost.
---

# Architecture review

## Purpose

Find changes that make the next feature harder to implement safely. Tie each finding to a concrete failure or a recurring cost.

## When to use

Use this when a change crosses modules, adds storage, repeats a rule, introduces a shared abstraction or proposes deleting apparently unused code. Keep the review read-only unless fixes are requested.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and module instructions (`AGENTS.md` or `AGENTS.MD`) and any relevant `S.md`. Compare `md_specs/`, `docs/architecture/` and `docs/decisions/` with traces in `md_protocols/` and findings in `md_reviews/`, using project equivalents where available. Establish the base and candidate revisions, including relevant staged, unstaged and new files.

## When to ask before acting

Check history and support commitments first. If two possible review targets or compatibility policies change the verdict, ask which applies. For example, “Must the new endpoint accept cursors from the previous release?” Continue reviewing unaffected paths. Keep the compatibility verdict open until the user resolves the ambiguity.

## Procedure

1. Follow one changed behavior from the entry point to the component that owns the decision and the authoritative data. Trace a second caller such as an export, worker or older client. Mark new dependencies, writes and cached copies.
2. Search by behavior as well as by name. Compare inputs, boundary cases, outputs and reasons for change. Use files frequently edited together as leads. Check the actual changes before inferring coupling.
3. Distinguish shared policy from deliberate checks at different boundaries. A file picker can give immediate feedback while the upload service enforces the limit for every client. Check what happens when the configured limit changes or the API is called directly.
4. Test the dependency direction. Look for screens querying storage directly, cycles, and parallel services that can write incompatible state. For a new copy of data, trace how an update or deletion reaches it.
5. Simulate the next realistic change. Count the independent decisions that must change together. Recommend the smallest correction, preserving distinct business rules. For proposed removals, check registrations, configuration, external consumers and supported older versions.

## Verification

Try to disprove the claim on the same revision. If a list and its export promise identical ordering, supply records tied on timestamp across a page boundary. Compare the ordered IDs from both paths with the expected sequence. Trace any gap, duplicate or ordering difference back to the responsible query.

## Common failure modes

- Two similar functions may implement policies that change independently.
- A search for direct references can miss dynamic dispatch and public integrations.
- Moving code behind a shared interface can leave both original decisions intact.

## Stop conditions

Stop once findings have a reproducible case or a precisely located source trace. Mark unresolved ownership or compatibility as a question. Avoid expanding a local review into a repository rewrite.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Order findings by impact. Give the location, affected caller, violated rule or maintenance cost, evidence and smallest corrective check. If none are confirmed, summarize what was examined and what remains uncertain.

## Related textbook sections

- [Finding redundant code without merging distinct rules](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-growth-duplicates)
- [Splitting modules and managing dependencies](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-growth-boundaries)
- [Recognizing unnecessary complexity](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-complexity)
- [Verifying that code is safe to remove](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-dead-code)
