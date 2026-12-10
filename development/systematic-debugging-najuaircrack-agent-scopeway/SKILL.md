---
name: systematic-debugging
description: "Diagnose a reproducible defect, failed check, crash, hang, or repeated speculative fix; trace evidence to a cause before repairing it."
license: MIT
---

# Systematic debugging

Read the failure, affected source, caller, instructions, and diff. Use `node tools/scopeway.mjs route` to retrieve the rules for that boundary. Recover current work with `node tools/scopeway.mjs resume` when a task already exists.

Reproduce the original trigger with the smallest useful observation. Trace producer, contract, consumer, ownership, lifecycle, and error path. Distinguish observed facts from hypotheses. Choose a falsifiable hypothesis and a check that separates it from a plausible alternative. Avoid repeated speculative patches or unrelated rewrites.

Repair the cause in its owning module. Add a regression check when it catches meaningful behavior, including a case that should remain allowed. Run the original trigger and affected normal/failure paths through their usual entry point. Build success alone does not prove runtime recovery.

Before declaring the repair verified, route with `--phase verify` and compare tests with each changed public input and independent branch. Reproducing the original defect is necessary for the fix but can leave null, type, limit or option-composition gaps. Use the verification skill's contract-case workflow when the boundary warrants it.

If a strategy fails, retain the evidence and revise it while actionable authorized work remains. Record unresolved acceptance and one executable next step in the same task record. Report passed, failed, pending, and untested outcomes separately. Write clear working code; retain necessary directives/notices and brief non-obvious why, without narration or placeholder comments.
