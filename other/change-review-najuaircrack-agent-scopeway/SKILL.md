---
name: change-review
description: "Review an actual patch for correctness, contract changes, lifecycle, authorization, regressions, and maintainability; use for requested review or consequential changes."
license: MIT
---

# Change review

Inspect the actual diff, affected entry point, caller, applicable rules, and checks. Use `node tools/scopeway.mjs route --phase review` for the changed files or module, and `node tools/scopeway.mjs resume` for current acceptance when the task is substantial.

Trace producers, contracts, consumers, authority, ownership, cancellation, retries, cleanup, and failure paths. Check that public behavior matches the requested outcome and current user amendments. Prefer a concrete reproducible defect over style preference. Review shared changes with an unfamiliar allowed case so one example has not become a universal product assumption.

Check meaningful negative controls and evidence identity. A submitted claim is not an independent receipt; compilation is not runtime proof. Preserve unrelated edits and inspect only necessary private data. Review clear working code, not comment volume: remove obvious narration or unfinished-code substitutes while retaining licenses, directives, and brief non-obvious why.

Review test strength separately from implementation correctness. Compare each changed public input and independent branch against actual assertions, including allowed boundaries and rejected types or values. A fully passing suite can still omit these cases. Where useful, inspect a contract-case report from the verification workflow and safely replay a relevant fault in isolated scratch; do not infer quality from test count or syntax failures.

Challenge the evidence's distinguishing power: would these assertions catch changed ordering with distinct inputs, coercion of a wrong type, rejection of a permitted extreme, lost precision at an adjacent value, or a hardcoded example? For inclusive limits, inspect the assertion that the exact endpoint succeeds. When a prior success changes later eligibility in the same call, inspect an assertion whose starting state allows both operations and whose earlier mutation changes the second outcome. Use only properties promised by the affected contract. Check the real producer/consumer path and relevant recovery sequence. Add missing witnesses within the authorized change.

Report actionable findings with location, trigger, consequence, and verification. Keep required failed or untested acceptance visible. When repairs are within the authorized task, complete and verify them rather than handing back a list of avoidable issues.
