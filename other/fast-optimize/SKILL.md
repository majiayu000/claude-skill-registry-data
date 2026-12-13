---
name: fast-optimize
description: Implement same-language performance improvements on a measured Fast Anything V3 hotspot. Use for algorithm changes, caching, batching, memory or concurrency work.
---

# Optimize in the project language

Recover the session with `fast_history` and `fast_status` or profile a trusted workload with `fast_scan`. Set `mode` to `native` in both `fast_plan` and `fast_prepare`. Select the exact symbol and a strategy returned by the plan. For a workload-only session, explicitly choose the source file with `focus` and independently establish where time goes. Ensure the measured command prints a deterministic result or declares output files. The CLI equivalent is `fast-anything prepare --native --session ID --strategy algorithm --json`.

For TypeScript, distinguish the source function from the emitted runtime module. Edit only the source and verify the build regenerates the module. Inspect the preselected checks and loader. If a built-in rewrite fits, `fast_go` can try it directly. With `bundle: true` it tries up to three related measured functions. For explicit changes in several files, supply `focus` and an `also` array of up to seven other measured functions to `fast_prepare`. Every target requires a real change and its own replay.

Call `fast_context` with the session and focus before editing. Check whether a caller controls repeated queries or serial waits. Respect rate limits and data dependencies. Validate the order of duplicate matches and object identity when indexing lookups. A repeated argument list can still depend on mutable state.

Work inside the returned workspace only. Inspect the callers, type guarantees and tests. Reduce repeated work at its cause. Preserve ordering, aliasing, mutation, exceptions and write semantics. Check invalidation and memory retention before choosing a cache. Keep independent ideas in separate attempts from the same base.

Call `fast_verify` with the session and attempt IDs after editing. Check `result.replay.targets` for each function and `result.timing` for the full program. If the behavior changes, revise the same attempt from the observed failure. If evidence is insufficient, report why. Do not lower the threshold to get a pass. Review `fast_diff` and `fast_report`. Apply only within the user's authorized scope.
