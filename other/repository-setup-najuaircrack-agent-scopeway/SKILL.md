---
name: repository-setup
description: "Configure Agent Scopeway in an existing repository, preserving its instructions, edits, runtimes, and project policies; use for setup or adoption, not an ordinary code change."
license: MIT
---

# Repository setup

Inspect the intended repository, its diff, scoped instructions, first-party manifests, commands, protected paths, design guidance, and existing skills. A package directory named packages can contain real source. Keep independent runtimes and lockfiles independent.

Use the package CLI to prepare a dry-run installation plan against the chosen root. Resolve actual conflicts with existing rules or managed files before applying dependent changes. An already authorized nonconflicting setup does not need another approval round. Do not publish, add paid tools, change accounts, or replace project policy through setup.

After installation, use `node tools/scopeway.mjs route` for applicable rules and `node tools/scopeway.mjs verify` for installation evidence. Check command discovery, selected skill integrity, contained paths, safe repeat installation, and a resume case through `node tools/scopeway.mjs resume`. Separate these checks from application acceptance.

Leave working commands, preserved policy, actual limitations, and the next project action. Keep one task source for substantial work; small reversible setup repairs can use the diff and proportionate checks. Produce readable working configuration and code. Comments cannot replace behavior, tests, or missing implementation; retain necessary notices and short non-obvious why.
