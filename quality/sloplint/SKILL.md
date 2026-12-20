---
name: sloplint
description: 'Use when running sloplint, interpreting its findings or exit status, configuring an explicitly requested scan, or fixing reported code-quality defects in any of its thirty languages. Not for other linters.'
---

# Run sloplint and repair findings

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Use [sloplint](https://github.com/gosuda/sloplint) on a named project or path set. It analyzes syntax, not types or security guarantees. Its suggested fixes require review.

Keep a scan read-only unless the request authorizes repairs. Installation, policy changes, baseline creation, commits, and publication need separate authority.

## Establish the scan

1. Locate the project, requested paths, and existing CI or task-runner invocation. Reuse that invocation instead of inventing a new policy.
2. On first use or a version change, inspect `sloplint --version`, `sloplint --help`, and `sloplint check --help`. If the binary is missing, report the missing prerequisite. Do not install it automatically.
3. Resolve the root. `--root DIR` pins it. Otherwise, `--config FILE` supplies its directory. Without either, the nearest ancestor containing `sloplint.toml` or `.git` supplies the root, then the current directory.
4. Read the selected config. Without `--config`, the root's `sloplint.toml` applies. Read the configured strictness, mode, failure severity, minimum confidence, skipped-file policy, exclusions, and baseline before choosing flags. Do not create a config merely because none exists.
5. Run `sloplint rules` to inspect effective rules. Use `sloplint rules ID` for a reported rule's rationale and presets. Preserve the check's root, config, and strictness flags in these queries.
6. Check the installed version's help or rules before declaring a language unsupported. Within the requested paths, lint supported formal specifications and proofs alongside implementation files. Respect configured exclusions.

## Run and interpret

From the resolved root, the normal structured scan is:

```bash
sloplint check --format json
```

Add requested paths after `check`. Use `--format agent` for compiler-style findings with context and fix guidance. Preserve the repository's approved flags when its invocation differs.

Every run analyzes the whole root. Paths restrict reported and gated findings, not analysis. Without paths, the current directory limits reported findings when it lies within the root. Run from the root for a whole-project report.

Capture stdout, stderr, and the actual exit status. Do not let a logging pipeline replace the scanner's status.

- `0`: the configured gate passed. Lower-severity findings can remain.
- `1`: the configured finding gate or skipped-file gate failed. Ratchet mode compares findings with its baseline.
- `2`: a usage or configuration error prevented a valid result. Read stderr and correct the actual cause.
- `3`: an I/O or output-write error interrupted the run. Report the affected operation.
- Any other status: report it unchanged. Never describe a failed or interrupted scan as clean.

Read findings, rule identifiers, severity, confidence, and the summary from the actual output. Report skipped files separately. In ratchet mode, the skipped-file gate concerns newly skipped paths.

A `meta/parse-error` means the affected file lacks normal analysis. A `meta/custom-cap` means custom-query results are partial. Neither proves the omitted code is clean. Invalid or unused suppression findings require correcting the directive, not hiding the diagnostic.

## Repair without changing the gate

1. Open each cited location and its surrounding behavior. Query each rule once. Decide whether the proposed change fixes a real defect or only matches a syntax heuristic.
2. For authorized repairs, change the code while preserving observable behavior. Prefer a clearer data flow or boundary to moving complexity into wrappers.
3. Preserve existing tests that protect a real consumer-visible invariant. Use an existing failing test or reported failure as the reproduction. Add a test only when the relevant behavior lacks meaningful coverage.
4. Keep strictness, mode, failure severity, confidence threshold, exclusions, rule levels, and baselines unchanged. Do not lower scrutiny to clear findings.
5. A false positive requires a concrete explanation and an explicitly approved narrow exception. Never add a suppression because a real defect is inconvenient to fix.
6. If a suppression is approved, `sloplint-allow(RULE): reason` covers its comment and the next line. `sloplint-allow-file(RULE): reason` covers the file. Prefer the smaller scope and state the invariant that makes the finding inapplicable.
7. Run `sloplint init` or `sloplint baseline` only when requested. A baseline records existing findings as accepted debt. Confirm before replacing existing configuration or baseline content.

## Verify and report

Rerun the exact original check with the same root, paths, config, and gate flags. A targeted `sloplint check PATH --rule ID` can diagnose a repair, but it does not replace the original check.

Run the narrow repository-native proof for changed behavior, then any required repository gate. Do not repeat an unchanged successful check merely to gather more receipts.

Report the command, version, scope, config, exit status, remaining findings, skipped coverage, and native proof. Separate a passed gate from zero findings. If findings or tooling failures remain, state them and do not claim completion.
