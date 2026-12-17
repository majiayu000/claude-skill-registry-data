---
name: run-general-qa
description: "Run a broad QA pass on a project, including requests to check everything, review release readiness or find, fix and retest defects. Use for multi-step project checks. For a single result, supplied log or visual-only review, use the narrower workflow."
---

# Run General QA

Answer whether the project works for its intended users, how you know, and what remains untested. Match the scope of the request.

## Set the boundary

- Resolve the target and read the relevant project instructions, manifests, lockfiles, wrappers and CI steps. Identify primary user journeys, required checks and release risks. For example, a working build may still ship a broken command-line entry point.
- Record the starting revision, branch, staged changes, local edits and untracked files where available. Capture a diff or content fingerprint for files a check could rewrite, especially already modified paths. An unchanged status list can hide changed contents. For ordinary folders use a file comparison.
- An audit is read-only. For a combined QA and repair request, fix the in-scope defects and verify the result. Preserve unrelated work. Keep dependency changes, snapshot updates, account access, migrations, publishing and deployment within explicit authorization. Avoid shared data and paid services unless authorized.

## Check the project

Select relevant sections of [surface checks](references/surface-checks.md). Map the important risks to available evidence. Consider repository hygiene, configuration, static checks, automated tests, builds, packaging, primary workflows, UI, accessibility, documentation and privacy where relevant.

1. Inspect what declared commands actually run, including hooks and nested scripts. A command called `test` or `build` may write snapshots or contact a remote service. Prefer a safe component or disposable copy when needed. Avoid duplicate runs unless they answer a specific question.
2. Use the project's toolchain. Run cheap checks first, then exercise the product using isolated data. A passing exit code can hide skipped tests or zero collected cases. Check counts, outputs and the behavior that matters. Keep going with independent checks when a step fails or is unavailable.
3. Capture enough to reproduce each failure. Separate a defect from missing tooling, permissions, infrastructure or an intermittent result. Avoid inventing commands or treating an unrun check as a failure of the product.
4. For authorized repairs, reproduce the problem, make a focused change, rerun the original failure and recheck affected paths. Retain earlier failures as history. Judge the final revision using current evidence.
5. Compare final files and Git state with the baseline. Account separately for existing edits, requested repairs, expected temporary outputs and unexpected changes. Preserve evidence of surprises and avoid reverting user work. Stop only processes you started.

## Report the outcome

Lead with a verdict scoped to the project and revision checked.

- **Passed** when applicable checks pass, required risks are covered and any remaining gaps are supplementary or covered by equivalent evidence. A verified, authorized edit is compatible with a pass.
- **Needs attention** for an unresolved failure, an unexpected change to the project, or a material untested risk after other checks ran.
- **Blocked** if the target cannot be identified or no meaningful check could run.

Summarize the decisive evidence, fixes and reruns, coverage gaps, workspace changes and any useful next step. Describe the limits of substitutes. A partial test pass cannot establish release readiness. Keep private data and raw logs out of the summary.
