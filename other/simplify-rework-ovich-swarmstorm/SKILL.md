---
name: simplify-rework
description: "Check: use when a whole codebase has piled up dead code, unused exports or duplicate implementations and should be cut back. Produces a ranked audit, approved cuts made through simplify, and a guard."
---

**Detection is deterministic, deletion is narrow**: tools find, the person chooses, and each family is cut by the `simplify` skill handed its files, never a mandate to look around.

| Phase | Produces | Stops for | Read |
|---|---|---|---|
| 1 Audit | families ranked by lines saved over risk, each with its evidence, its kind (dead, superseded, duplicate) and its reach | the person's choice and order | `references/audit.md` |
| 2 Cut | one approved family per pass, through the `simplify` skill, the audit as its brief | that skill's stops; a duplicate's survivor needs the person's yes | |
| 3 Guard | a check that fails on new dead code, and the done-rule for the work that creates it | the person's yes on each | `references/guard.md` |

"Where is the dead code": 1, then stop. "Clean up" with an approved audit: 2, family by family. "Stop it coming back": 3. **No new dependency without the person's yes**, not an analyzer, not a CI step. Where the project plans its work in documents, each family is one piece of work.
