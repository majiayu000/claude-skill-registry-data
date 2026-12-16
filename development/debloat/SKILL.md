---
name: debloat
description: "Cut an artifact that has accreted into bloat, prose or code, to its load-bearing density, meaning and behavior preserved. In prose: padding, over-qualification, fused sentences, walls of enumeration, adjacent restatement. In code, behind green tests: comments that restate the code, commented-out code, vague TODOs, dead code, debug leftovers, guards on guaranteed values, pass-through wrappers, single-use helpers, and nesting a guard clause flattens. Use when the person names an artifact, section, file list, or diff that is correct and current but verbose, patched-over, or slop-filled and wants it tight without a full rewrite; when they ask to clean up, deslop, or remove AI slop from code or recent changes; or when a pipeline the person invoked passes that scope on. Acts only inside that scope."
---
Cut a bloated artifact, prose or code, to its load-bearing minimum: same meaning, same behavior, less text.

## Goal & Workflow
Trim excess in sound, current work within the exact human-named/pipeline scope without changing meaning, behavior, or signatures (rewrites -> `re0`, cross-doc duplication -> `ssotize`, code style -> `re0-style`).
1. **Pin & Outline.** Read end to end; note in 1 line what each section conveys or each code unit does.
2. **Lock code first.** Find existing behavior tests in scope, add the narrowest test pinning uncovered observable behavior (keep with change), and run green (stop before cutting code if red; prose still proceeds without text-pinning tests).
3. **Find excess.**
   - *Prose:* padding, dispensable qualifiers/parentheticals, multi-idea fused sentences, long enumerations replaceable by rule + short list, adjacent restatement, decision history where rule suffices.
   - *Code:* ask per unit: delete if unneeded -> reuse codebase helper -> use stdlib/installed dep -> simplify. Flag restating comments, commented-out code, vague TODOs, dead code/unused imports/unreachable branches/debug leftovers, repeated branches, guaranteed-value checks, pass-through wrappers/single-use helpers, deep nesting flattenable by guards.
4. **Compress in place** (move nothing to other docs). In code, cut one class at a time rerunning the lock + repo test/lint/type checks after each (revert if red): comments -> dead code -> defensive checks -> repetition -> nesting -> abstraction. Keep every load-bearing rule, fact, constraint, example, and behavior; skip uncertain code cuts.
5. **Hand off & Cold-read.** Hand cross-doc duplication to `ssotize` and drift to `re0` without touching outside scope. Re-read cold (via the **shower** skill if installed) and cut any remaining excess.

## Rules & Verification
- Preserve voice, structure, public signatures, types, and intended tutorial/example richness; add no abstraction or dependency. Keep load-bearing code: *why* comments (business rules, edge cases, workarounds, tickets, regex/algorithm, shortcut ceilings, given/when/then markers), trust-boundary guards unless proven redundant by hostile-input test, reflection/string-dispatched/rollback paths, multi-impl/testability/framework seams, and lookalikes with distinct intents.
- Cite [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) if consulting a tell list; route em-dashes last to `dedash` and stack nouns to `detool`. Report (never cut) perf rewrites, idiom/layering changes (`re0-style`), module splits, or extra tests. On first-contact surfaces (quickstart, picker, install), keep 1 action + 1 link to existing explanation and report sibling first-contact surfaces repeating cut prose. No-bloat runs change nothing. Edit safely (assert target/MISS, UTF-8/`PYTHONUTF8=1`, per-occurrence).
- Confirm: all load-bearing claims/behaviors survive; code cuts locked and checks green; cold-read passes (`shower`); non-excess/external findings handed off. Report scope, lock tests, cuts by class, keeps/skips with reasons, and handoffs.
