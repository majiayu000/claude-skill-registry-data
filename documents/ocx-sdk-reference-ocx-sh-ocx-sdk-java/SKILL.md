---
name: ocx-sdk-reference
description: Depth files behind the ocx-sdk rule, loaded on demand. Use when the ocx-sdk rule routes you to a depth file, when a task cites an SDK-<AREA>-NN rule ID the index only summarises, or when you add or wire a check for an SDK clause.
license: Apache-2.0
metadata:
  keywords: sdk,ocx,family-contract,conformance,generated-code,retry,provision,reference
  summary: Depth files behind the ocx-sdk rule
user-invocable: false
---

# ocx-sdk-reference

Depth for the `ocx-sdk` rule, installed with it. The rule index says which file fits the task. Read that one file and not the whole set.

| File | Holds |
|---|---|
| [contract.md](contract.md) | the rationale and the verification block of each clause, SDK-WRAP-01 to SDK-API-01 |
| [languages.md](languages.md) | the Rust and Java mapping of every clause to its task or test, and what the Python SDK lacks |
| [gates.md](gates.md) | copy-ready commands for each check, grouped by language |
| [docs.md](docs.md) | the documentation lessons for an SDK site, SDK-DOC-01 to SDK-DOC-11 |

A command in these files is real only where the text says so. A check marked as created by a later plan step does not exist yet. Treat it as a gap, not as a pass.

A lesson that holds for every SDK goes back into these files. The section "Keep this rule current" of the `ocx-sdk` rule says how.
