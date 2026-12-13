---
name: fast-port
description: Evaluate or implement a cross-language port with Fast Anything V3. Use when selecting a target language or comparing a native extension against an in-language fix.
---

# Compare port targets

Use `fast_inspect` to find the project's representative commands. Measure one with `fast_scan` or resume an existing session. Inspect the measured callers and state in `fast_context`. Use a full scan before ranking a port when a quick scan left dependencies unresolved. Ask `fast_plan` for `mode=port` and inspect `fast_languages`. Match target choice to data layout, current build system, deployment platforms and maintenance cost. Measure whole batches when individual calls are tiny. For an I/O bottleneck, explain why a port is unlikely to remove the wait. If the user asked only for advice, return the ranked recommendation and uncertainty.

A source family in `fast_languages` may only have whole-workload verification. Select a source file for `workload` sessions and obtain independent evidence for a port before introducing another runtime. A port recommendation never substitutes for timing.

For implementation, call `fast_prepare` with the session, focus and explicit target. Use one focus per port. Keep multi-function comparisons in the original language. The CLI equivalent is `fast-anything prepare --session ID --target cpp --json`. Keep the original API and a fallback in the target source file. Add fresh sources under `native/` and a reproducible build via `native/build.py` or `native/build.mjs`. Build from the project root. Avoid new dependencies unless the project needs them. Preserve numeric range, Unicode and exception behavior.

Verify with `fast_verify` on that attempt. Read the verdict from `outcome` and check the returned evidence level. Include conversion, startup and all library loading in the timed path. Check that the compiled code actually runs. Compare with a separately prepared local strategy unless the user specifically limited the target. For a custom build, document the command needed again after applying the patch.
