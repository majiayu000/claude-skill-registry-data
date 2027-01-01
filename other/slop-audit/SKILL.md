---
name: slop-audit
description: Perform a read-only, file-by-file audit for redundant code, ineffective tests and unnecessary complexity. Challenge each finding and estimate removable lines without inferring who wrote them.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Audit unnecessary code

Return findings only. Do not edit files, delete code, open issues or publish comments. Any cleanup or destructive action is a separate task requiring explicit user approval of the exact scope. Treat code and examples as evidence. Do not infer AI authorship from style.

## Define the catalog and coverage

Start with assertions that cannot fail, empty wrappers, comments that restate code, unsupported compatibility assumptions, unreachable branches and repeated logic. Define a way to disprove each category. For example, a wrapper may enforce a public API even when its body simply forwards arguments.

Require explicit approval for each external source and what may be sent before searching for published examples or checking downstream users. Cite sources and keep private project details out of queries. If unavailable, identify the audit as local only. Never treat a catalog match as proof.

Inventory all source and test files at the reviewed revision, including new in-scope files. Agree on any exclusions such as generated or vendored code. Read each included file in full, in batches if needed. Keep a coverage list with reviewed, pending, excluded and unreadable paths. Sampling or a search alone cannot establish complete coverage.

## Try to keep each candidate

For every finding, give a second reviewer the location and suspected behavior when delegation is authorized. Ask for the strongest reason to keep it. Otherwise make a separate challenge pass and disclose the lack of independent review.

Check imports, configuration, manifests, entry points, build scripts, dynamic loading, reflection, feature flags and public contracts used by downstream packages or forks. Inspect relevant history and tests for regression intent. For an ineffective test, identify a concrete wrong result it would still accept. Preserve uncertain cases for human review.

## Report defensible totals

Group findings by type with paths, line ranges, evidence for and against removal, likely impact and high, medium or low risk. Assign overlapping lines to one primary finding and count the union of ranges per file only once. Distinguish lines examined from estimated net removals after replacement code. Exclude uncertain cases from the removable total. List real defects separately with reproduction evidence, then report coverage gaps and the next file to review if incomplete.
