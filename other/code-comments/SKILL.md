---
name: code-comments
description: Write code comments that explain why and prune noisy comments and docblocks.
disable-model-invocation: true
---

- **Repository conventions.** Read `CODING_STANDARDS.md` and `ARCHITECTURE.md`.
- **Good comment criteria.** Prefer extracting named helpers or fixing hacks over writing explanatory or excuse comments; prune comments that add noise, hide hacks, or drift from code, and keep comments that express what clear names, types, and tests cannot:
  - **Why, not what.** Explain ordering invariants, concurrency constraints, platform quirks, or failure modes behind non-obvious code.
  - **Public contracts and required directives.** Preserve required public API docblocks and justified linter, type, or scanner directives defined in `CODING_STANDARDS.md`.
- **Bad-pattern audits.** When auditing existing comments or docblocks, read [`references/bad-patterns.md`](references/bad-patterns.md) and apply its ten-pattern table.
