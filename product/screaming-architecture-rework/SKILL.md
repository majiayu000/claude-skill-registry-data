---
name: screaming-architecture-rework
description: "Check: use when a codebase is split by technical layer instead of by what users do, and should be regrouped by feature. Produces a product map, an audit with proposed moves, the moves, and a guard."
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; Node 22.5 or later.

**Moves, never logic**: a regrouping that also edits behaviour hides the change among thousands of path lines. The map says where each file goes, the checker what is left, the person chooses, and each pass moves one feature and changes nothing it does. The standard (the map, the bar at merge, the lessons for a flagged dependency) is the `guide-screaming-architecture` skill's: load it first.

| Phase | Produces | Stops for | Read |
|---|---|---|---|
| 1 Audit | the map drafted with the person; every entry with its files, spread, hidden concepts and word drifts, each with its move; product findings apart; the tree after | the person's choice | `references/audit.md` |
| 2 Choose | the tree, the moves taken, the product findings to take up | nothing moves before it | |
| 3 Move | one feature or area per pass, the suite green | a move that needs a logic change | |
| 4 Guard | the map committed as the project guide (the guide's `references/product-map.md`), the checker base-relative in the done-whens and the conventions file | the person's yes on each | |

An audit ask: 1, then stop; an approved audit: 3, feature by feature; "stop it drifting back": 4.

- **The map is the person's**, drafted from the product's surfaces, never from the folders as they are.
- **Moves first, then renames, in separate commits**; only import paths change, the suite green after each pass; tidying a function you move is a later piece of work.
- **A flagged dependency is fixed by the guide's lessons, never by renaming the file.** A name the wire, the store or a published interface keeps stays, noted in the map.
- **A pass is done** when `$T screaming-architecture-check --all --scope <the moved area>` reports nothing left there.
- **A product finding is never applied unasked**: a duplicate verb, an unnamed screen, a hidden concept is written for the person, apart from the moves.
- **No new dependency without the person's yes.** Where the project plans its work in documents, each feature's pass is one piece of work.
