---
name: detool
description: "Make durable artifacts portable by replacing incidental stack, vendor, model, CLI, path, quota, or harness nouns with the mechanism they mean, while keeping provenance, runbooks, and tool-subject claims concrete."
---
Remove incidental tool coupling from artifacts meant to outlive the stack that wrote them.

## Goal & Workflow
Keep durable artifacts actionable across changes of agent, harness, OS, vendor, model, or toolchain by replacing incidental stack nouns with the underlying mechanism.
1. Read artifact end-to-end and classify each section (**role before edit**): durable/portable content, provenance/operational record, or tool-subject claim.
2. Sweep durable content for incidental coupling (harness paths, vendor CLIs/flags, model/product brands used as mechanisms, tool env vars, quotas, UI steps, cache homes, session files, version-pinned quirks stated as timeless).
3. Replace with neutral **mechanism, not euphemism** preserving actionable detail (e.g. "sum usage records in session execution log", not "check the logs"); if neutral wording loses the action, keep concrete example labeled as example.
4. Keep concrete paths/commands/flags/products in provenance, logs, runbooks, tool-targeted how-tos, exact repros, and comparative/tool-subject claims.
5. Re-read from another stack to verify portability/executability; report neutralized couplings, deliberate keeps, and role judgments.

## Rules & Verification
- Outside the tell-remover family (handles tool portability only); no-hit passes change nothing; edit safely (assert target/MISS, UTF-8, per-occurrence, script large structural moves).
- Confirm: all edits were in durable/portable content, mechanisms stayed actionable, kept tool nouns are provenance/operational/subject claims, and report lists edits, keeps, and judgment calls.
