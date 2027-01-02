---
name: design-system
description: Create, extract, merge, or update a design system that agents read before UI work (principles, tokens, registers, components, reject rules, exemplars, platforms), including turning repeated design corrections into rules and sharing one system across several products.
argument-hint: "[create|extract|merge|learn|audit] [paths or repos...]"
---

## Context

Design docs here: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | head -8); echo "${out:-(none)}"`

Design system pointer: !`out=$(find . -maxdepth 2 -name AGENTS.md -not -path './node_modules/*' -exec grep -hiE '^(- )?design system:' {} + 2>/dev/null | head -3); echo "${out:-(none)}"`

Token files: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)(tokens?|theme|globals)\.(css|ts|json|swift|kt)$' | head -8); echo "${out:-(none)}"`

## Instructions

**The one rule: a design system holds the user's taste as exact, checkable rules with their reasons, and every product that shares that taste reads one copy.** It follows the format in [references/format.md](references/format.md). Open [examples/system.md](examples/system.md) before writing, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Pick one mode** from `$ARGUMENTS` or the request: `create` a system from the user's direction, `extract` one from existing code and docs, `merge` several products' systems, `learn` rules from the corrections in one or more sessions, or `audit` whether an existing system is still true and its exemplars still current. Paths or repositories in the arguments name the evidence; without them, use this repository and the repositories its design docs and the conversation name.
2. **Gather the evidence before writing a rule**: every `DESIGN.md` and design section of an `AGENTS.md` in scope, the token files, the component library, and the user's own words.
   - In `learn`, read the corrections, the way `distill-session` does when installed: explicit corrections, silent edits to files an agent wrote (the edited value is the rule), repeated nudges (record the value they landed on), reverts and rejected variants, and confirmed choices a fresh agent would not repeat.
3. **Write each rule with an exact value and its reason.** A value is a duration, a radius, a gray step, a type size, or a row height, never "subtle" or "dense" alone.
   - A rule inferred from the evidence, which the user did not say, edit, or confirm, is marked as a proposal. General good practice stays out of the system file; the report may offer it.
   - A reason the user never gave is marked *inferred*, because a wrong reason gets extended to cases it does not fit.
   - Mark each rule as a principle that holds on every product, a pattern with the case it fits and its cost, or a default value a product may change with its reason. A system written as fixed values everywhere gets applied as a template.
4. **Write layout as relationships.** Map the distances inside an item, within a group, between independent sections, and at a page edge to the existing tokens. Say which owner supplies each distance and what changes with density or available width.
5. **Settle the provider, the built-in copy, and the fonts** by the Internationalization section of [references/format.md](references/format.md) when the products ship or plan more than one locale. Inventory the built-in copy from the component source, accessible names included. A locale, stack, or fallback the user did not choose is a proposal.
6. **Choose one exemplar per component** across every product in scope: an implementation that changed recently, follows the tokens, and is tested where tests exist. Name the stale or token-bypassing repositories that are not exemplars, because a stale reference teaches the old design.
7. **Decide which file each rule belongs to.**
   - In `merge`, every principle and register value that two or more products share moves into one shared system, and each product's file keeps `extends:` and only its differences. A principle or value that differs in substance stays in each product, never averaged.
   - In `learn`, a correction lands in the product it was made on. It moves into the shared system only when a second product receives it or the user says it holds everywhere, because otherwise one product's answer becomes every product's constraint.
8. **Propose a check for every rule a match on code can enforce**, with its file and pattern, because a check runs every time while a sentence is skipped once the context fills. The Checks section lists only checks that exist, so a proposed one goes in the report.
9. **Write the system and its pointers**: the shared file in the repository that owns it, each product's `DESIGN.md` with its `extends:` lines, and one `Design system: <owner>/<repo>:<path>` line in each product's `AGENTS.md`. A system shared by the user's private products is packaged as a skill (`extends: skill:<name>`) that holds only the taste. Exemplars, paths, and token files stay in each product's `DESIGN.md`, because the skill may be published while the products are private.
10. **Report** each rule's source, the proposals awaiting the user with their inferred reasons, the proposed checks, and the repositories excluded as exemplars and why. Leave the tree uncommitted.

### Rules

- Never copy another organization's design system into the user's. Take a pattern through `mirror-reference` when installed, and re-express it in the user's own tokens.
- Token values live in their source files. The system points at them and names only values the code does not hold.
