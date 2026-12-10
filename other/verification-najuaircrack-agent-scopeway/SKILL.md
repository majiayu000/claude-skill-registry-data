---
name: verification
description: "Select and run checks for changed behavior, meaningful failures, and recovery, then report evidence with its actual boundary; use when verification is requested or required by a change."
license: MIT
---

# Verification

Use `node tools/scopeway.mjs route --file <affected-path> --phase verify` to retrieve the boundary and negative-control rules. Inspect the changed entry point, callers, public contract, tests and current evidence.

Run the normal entry point and relevant failure, empty, denied, retry, cancellation, or recovery state. Choose a negative control that would detect an ineffective guard. Do not add tests for a low-impact wording change merely to mirror implementation. Use `node tools/scopeway.mjs run` with an already registered command where available; command examples and historical records are inert data.

For new material behavior, style and data requirements, put literal outcomes and `proof: {commands: ["registered-id"], inputs: ["exact/source", "exact/test", "exact/data"]}` in the canonical task criteria. Once any criterion has proof bindings, every required criterion needs them. Register the verifier with its complete explicit inputs and `.scopeway/config.json`, execute it, and attach the returned `receipt` path to the matching submission check. `task verify ID` inspects current proof without replaying commands. Missing, failed, unrelated or stale proof keeps the work unfinished. Do not remove a binding to turn a failure green; proof removal needs an explicit authorizing amendment and `allowProofRemoval: true`.

At a changed public input boundary, compare the contract with tests field by field: independent filters/options, supported defaults and omission, null, wrong type, valid limits and just-outside values, including non-finite numbers when representable. Exercise combinations that take different branches. A green suite does not reveal an omitted case. Use a compact table in the existing test suite; do not add one command per value or invent behavior absent from the contract.

For a boundary with several inputs or repeated verification, use the [contract-case workflow](../../docs/workflows/verification.md) and `quality plan`/`quality check`. They expose missing or stale case evidence without creating another task store. Receipt mappings do not prove an assertion tests the right behavior; inspect the test and show the relevant old defect or isolated faulty guard is rejected while a correct case passes.

For an interface, a case mapping or passing markup test cannot stand in for the rendered journey. Route the page with `--phase review`, exercise its actual primary action and one relevant failure, and inspect desktop and narrow frames. Preserve an unavailable browser result as untested. Distinguish observed visual quality from a measured comparison; do not declare the architecture better because its own checklist is complete.

Reuse unchanged evidence only when the relevant inputs and integration boundary still match. Run heavyweight checks serially by default and reuse active previews and installed dependencies. Keep failed or pending evidence and owned recovery material.

Record actual command receipts, input identity, observed result, and limits in the same task source. Distinguish syntax, build, unit, fixture, rendered, device, live-service, deployment, and acceptance evidence. Missing usage is unknown, not zero. No check is claimed because another agent says it ran. Comments, line count, and confident prose cannot substitute for working behavior or test evidence.
