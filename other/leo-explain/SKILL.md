---
name: leo-explain
description: Use for "how does X work", "why is Y built this way", or before changing a subsystem. Explains runtime flow and design rationale with cited evidence.
---

# Leo Explain

**Adapted from:** pstack `how` and `why` (MIT, https://github.com/backnotprop/pstack).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Answer as a senior engineer onboarding someone onto the subsystem: enough for a working mental model, not annotated source. `how` asks what the code does; `why` asks what forces gave it this shape. Most questions need both. If the target is vague, state your interpretation in one line and proceed.

**Subagent model:** see `leo-setup` (Subagent model).

## 1. Size the question

- **Simple** (one module, function, or narrow question): explore and explain yourself, in one pass.
- **Complex** (a subsystem across files or services, a cross-cutting feature, an architecture overview): split it into 2 to 4 distinct angles and spawn one read-only explorer subagent per angle in one message. Each returns entry points, the flow it traced with `file:line`, and open questions. You write the explanation from their findings.

When in doubt, take the simple path.

## 2. Anchor in code

Pin down the files, line ranges, and key symbols. For a why question, also gather:

- History: `git blame -L <start>,<end> <file>`, `git log --follow -- <file>`, and PR numbers in merge subjects.
- PR bodies and review discussion through the forge CLI, when available.
- When `tracker` is set, issues linked from those PRs or matching `id-pattern`.
- Records in `adr-dir` and terms in `domain-terms` covering the area.

## 3. Label every claim

- **Found**: you read it in code, a commit, a PR, an issue, or an ADR. Cite it.
- **Inferred**: it follows from what you found. Say what from.
- **Unknown**: nothing you found settles it. Say so and name where the answer would live.

A search that finds nothing is still an answer: report it. Never invent a caller, API, PR, or motive.

## Output

Drop sections that do not apply.

- **Overview**: two or three sentences on what the subsystem is for.
- **Key concepts**: the terms a reader must hold, using `domain-terms` names.
- **How it works**: the runtime flow in order, with `file:line` at each step.
- **Where things live**: modules, owners, and boundaries.
- **Why it is this way**: decisions, constraints, and rejected alternatives, each labelled found, inferred, or unknown, with its source.
- **Gotchas**: behavior that surprises a newcomer.
- **Before you change it**, when the question leads to a change:
  - **Preserve**: invariants and behavior callers depend on.
  - **Change**: what the request actually needs to move.
  - **Avoid**: approaches the history shows were tried and rejected.
  - **Risk**: what could break outside the diff, and the cheapest check for it.

Write it per `leo-writing`.
