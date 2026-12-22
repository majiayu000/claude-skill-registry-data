---
name: dotnet-docfx-digest
description: >
  Use when the user wants to create, repair, audit, or complete DocFX docs for .NET public APIs, or has changed public API that needs namespace pages, XML comments, overwrite files, extension-member tables, examples, or build verification. Also use when the user wants Native and Docker run actions for DocFX examples. Exclude private/internal APIs.
---

# .NET DocFX Digest Steward

![.NET DocFX Digest](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/dotnet-docfx-digest/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

Maintain DocFX documentation for the public .NET API exposed by the target checkout. Ground each page in the API a consumer can call, the problem it solves and the result the reader can observe.

## Resolve the operation

| Invocation | Work |
| --- | --- |
| `dotnet-docfx-digest` | Audit and repair the repository, including existing examples. Resume an in-flight audit on a bare host re-entry. |
| `dotnet-docfx-digest repair` | Inspect and correct existing documentation. Review examples with missing or stale behavioral evidence even when they build, run and have zero validator diagnostics. |
| `dotnet-docfx-digest csrun` | Inventory the selected fences, preserve their consumer scenarios through conversion and generate synchronized run actions. Follow the requested runtime verification policy. |
| `dotnet-docfx-digest repair csrun` | Discover, establish expectations, inspect and execute, repair, regenerate, verify behavior and delivery, then close the documentation gates in this invocation. |

Treat `repair` and `csrun` as independent modifiers. `csrun repair` selects the same work as `repair csrun`. `generate-run-actions` is an alias for `csrun`. For the composed operation verify affected runnable examples on each supported transport, reusing current matching evidence. A repository-wide repair need not regenerate assets unless run actions were requested.

Honor an explicit namespace, public type/member, example (`uid#ordinal`), project, changed API, page, dry run or toolbar-only request. Map explicit type, member, namespace or individual example targets to repeatable `--uid <uid-or-uid#ordinal>` arguments, and project targets to repeatable `--project <hint>` arguments. Explicitly selected unchanged examples stay in scope; never substitute `--changed-only` for `--uid`. Without a target, operate repository-wide. A narrower question about a command or diagnostic needs only its pertinent reference. On continuation recover the previous scope, modes, tracked and untracked edits, packet and evidence from the session and working tree.

## Load guidance at the decision that needs it

| When | Read |
| --- | --- |
| Authoring pages, auditing a project, choosing packets, or running a representative dry run | [Documentation workflow](references/workflow.md). Use the relevant targeted, repository-wide or dry-run procedure. |
| Repairing existing docs, checking a review finding, or reviewing a new, changed or converted fence | [Behavioral repair](references/repair.md). Apply its queue and observation checks before closing the example. |
| Reviewing, modifying, designing, or converting examples involving framework integration, dependency injection, authentication, middleware, hosting, package ownership, or execution context | [Example architecture](references/example-architecture.md). Load before reviewing or modifying such examples to verify dependencies, application/hosting boundaries, lifecycle, and observation. |
| Generating, repairing or refreshing run actions, recipes, template assets or copy controls | [Run actions](references/run-actions.md). Use the existing generator for inventory, planning, validation, apply and synchronization. |
| Constructing or executing a compatible standalone program or xUnit test, or selecting a repository-backed alternative | [csrun composition](references/csrun-composition.md). Use the installed engine and its existing v1 contract. |
| Looking up CLI invocations, diagnostics, exit codes, reporting fields, timeout or execution profiles | [Script reference](references/scripts.md). Invoke the consolidated `Codebelt.Agentic.Cli` capabilities (`docfx` and `docfx-agents`) with `dnx`. |
| Placing or changing UID mappings, overwrite front matter or section order | [DocFX overwrites](references/docfx-overwrite-files.md). |
| Selecting links for deeper reading about a scenario | [Contextual source references](references/contextual-source-references.md). |
| Delivering paired execution instructions or running a pinned integration test in its real project graph | [One-shot examples](references/one-shot-examples.md). |

## Establish scope before edits

1. Locate the repository root and inspect `git status --short`, relevant diffs and the active DocFX configuration. Run `dnx Codebelt.Agentic.Cli --yes -- docfx-agents --repo-root "<repo-root>"` and read the resulting root `AGENTS.md`. Preserve content outside its managed block. Check the configuration's metadata inputs, content, overwrites, includes and destination. Codebelt uses `.docfx/docfx.json`.
2. Document public namespaces, types, delegates, members and extension methods. Keep XML comments, framework availability, namespace overviews and generated type pages consistent with the public contract. Work from the package's actual consumer entry points. Preserve supported APIs, target frameworks and assembly identities.
3. For an audit, run the fast `dnx Codebelt.Agentic.Cli --yes -- docfx --repo-root "<repo-root>" --json` and build the example inventory. Establish reflection-backed project packets with `--build-api-model --project-manifest <temp-path>` before repository-wide authoring. A source scan can miss APIs. If the resulting packets remain unusable, work sequentially from the assessment queue in namespace order and retain the build-backed final gate.
4. Finish safety, encoding, scope and overwrite-layout repairs first. Repair namespace orientation, availability and extension tables before adding missing type/member examples. Work through each packet's existing examples as well as its diagnostics. Changed files help prioritize a full audit. Only an explicit scope restriction limits coverage.
5. Read authored files before editing. Preserve in-flight work, hand-written prose, working links, related references, BOM and line endings. Only remove a historical URL after confirming a direct 404 or a replacement. Keep authored API Markdown inside the configured API overwrite locations (Codebelt `.docfx/api/namespaces/` and `.docfx/api/types/`). Availability includes belong on namespace pages. Keep Markdown paragraphs on single physical lines.
6. Keep queues, captures, evidence, draft requests and helpers in session storage or OS temp. Classify generated output before cleanup. Preserve authored files, config, source, project files and signing keys. Avoid broad restore or directory deletion. Only explicitly requested metadata cleanup may remove generated metadata the run relied on.

## Keep the documentation contract intact

Every public non-abstraction type and every public extension method needs a consumer example on the appropriate generated page. Use the existing generic-arity anchor rules for eligible families. Match the actual receiver signature and overload. Let DocFX render the Example heading from its mapping. Check the example lead and expected observation in the rendered order.

Unbound fences are complete library compilation units or explicitly labelled `// Program.cs` programs. Bind partial sources to their maintained context. Show the program or test that runs; identify a related pinned repository test separately. Preserve the supported Native and Docker delivery options together. Keep tests as evidence for consumer examples; leave test source and application startup under their existing ownership.

For [source-bound examples](references/example-architecture.md), retain enclosing braces, constraints, directives and complete implementations. Omit only unrelated declarations. Label literal excerpts and explain the context supplied by the linked project. A passing repository test cannot validate missing syntax or establish a claim about code the reader cannot see.

Use only pre-existing, approved and allowlisted compilation waivers. A missing dependency, difficult setup or empty example is repair work. If no source-backed example can be written, explain the omission and retain its unresolved inventory entry.

## Work to completion

For `audit`, `repair` and `repair csrun`, the tool hands out the work in small packets. One command starts the work, continues it, and resumes it after an interruption:

```text
dnx Codebelt.Agentic.Cli --yes -- docfx --repo-root "<repo-root>" --operation <audit|repair|repair-csrun> [<scope>] --next-packet
```

1. Initialize or resume from the live inventory. Follow `nextAction` and review each example in `packet` using [behavioral repair](references/repair.md). Use scoped compilation and run-action checks during repairs.
2. Record the observed results in `commands.reviewFile` and run `commands.save` after each packet. It persists the evidence, reconciles the ledger against the live inventory, and prints the next action. Use that response for progress counts and continue immediately.
3. When the current response offers `commands.finalGate`, run the required repository checks and the final gate against the final files. Follow the authoritative report's `nextAction`. Fix any actionable findings, refresh the queue, and rerun final verification after later edits.

Keep executing while the current queue or report identifies actionable work. A saved packet, successful repository builds and tests, successful sample compilation, passing Native and Docker runs for part of the scope, further repairable defects, a stale ledger or report, `canClaimCompletion: false` with actionable work remaining, or a remaining-work summary with executable next steps are non-terminal progress states. Use a fresh queue response after edits or stale reports. Do not pause to ask permission between packets. Between packets, send a short progress note with the current phase, packet, reviewed of total, repairs and blockers, then continue.

If one example cannot run, try to remove the blocker and capture the output. If that fails, save it as `unavailable-execution` with that `recoveryAttempt`, and continue with the others. The queue brings it back for a different recovery attempt. Do not describe a large workload, an incomplete ledger, ordinary repair work or a partially completed batch as an external blocker, and do not invent blockers to stop. End only when the authoritative report permits completion, when the user pauses or cancels, when `nextAction.stopAllowed` confirms exhausted external blockers after final checks with no independent actionable work remaining, or when an unavoidable host limit prevents continued execution. For an incomplete run, preserve the ledger, reviewed evidence and the exact resume command. Include the failing command, exit code, evidence and remaining scope where applicable.

For a completion claim, inspect the touched diff, build and test the target repository (preserving a root `.snk` when present or `-p:SkipSignAssembly=true` when keyless), record unrelated infrastructure failures separately, run `dnx Codebelt.Agentic.Cli --yes -- docfx-agents --repo-root "<repo-root>"`, and execute the single authoritative completion procedure for the active operation using identical scope flags (`--uid <uid-or-uid#ordinal>` repeatable, `--project <hint>` repeatable, or none for repository-wide):

| Operation | Authoritative completion procedure |
| --- | --- |
| `validate` (read-only check or non-repair validation only) | Run `dnx Codebelt.Agentic.Cli --yes -- docfx --repo-root "<repo-root>" --operation validate [<scope>] --build-api-model --validate-samples --verify-docfx-build --json`. Never use `validate` to close `audit`, `repair`, or `repair csrun`. |
| `audit` (bare `dotnet-docfx-digest`) | Work through the packets of `--operation audit [<scope>] --next-packet`; after final edits, run its `commands.finalGate`, which is `--operation audit [<scope>] --behavioral-ledger "<temp-ledger>" --build-api-model --validate-samples --verify-docfx-build --json`. |
| `repair` (`dotnet-docfx-digest repair`) | Work through the packets of `--operation repair [<scope>] --next-packet`; after final edits, run its `commands.finalGate`, which is `--operation repair [<scope>] --behavioral-ledger "<temp-ledger>" --build-api-model --validate-samples --verify-docfx-build --json`. |
| `repair csrun` (`dotnet-docfx-digest repair csrun` / `csrun repair`) | Work through the packets of `--operation repair-csrun [<scope>] --next-packet`; repair, regenerate and verify each packet's run actions with its `commands.runActions`; after final edits, run its `commands.finalGate`, which is `--operation repair-csrun [<scope>] --behavioral-ledger "<temp-ledger>" --build-api-model --validate-samples --verify-docfx-build --json`. |
| `csrun` (`dotnet-docfx-digest csrun` without repair) | Run `dnx Codebelt.Agentic.Cli --yes -- docfx --generate-run-actions --repo-root "<repo-root>" [--uid=<selector> ...] ...` under the requested verification policy; when documentation changed, close with `--operation validate [<scope>] --build-api-model --validate-samples --verify-docfx-build --json`. |
| Dry run | Follow [working-tree dry run](references/workflow.md#working-tree-dry-run) (`--dry-run --project-manifest` then `--resume-project-manifest --review-report`). |

Require the operation-aware build-backed final report before claiming completion. Always report the actual `operation`, `selectedUids` (when UID-scoped), `behaviorReviewRequired`, behavioral review counts (`examplesInScope`, `examplesReviewed`, `examplesBehaviorVerified`, `examplesSourceReviewedOnly`, `examplesUnreviewed`), outstanding obligations (`behavioralFindingsRemaining`, `behavioralEvidenceMissing`, `behavioralEvidenceStale`, `remainingGates`, `remainingWorkItems`), and `canClaimCompletion`. For repository-wide completion require `summary.fullVerificationRan`, `summary.deterministicGatesPassed`, and `summary.canClaimCompletion` true, `summary.remainingWorkItems` zero, empty `summary.remainingGates` and `summary.remainingDiagnosticsByCode`, zero new skip markers, zero interim artifacts, and zero outstanding behavioral obligations. For scoped (`--uid`, `--project`, `--dry-run`) or framework-narrowed runs, require `scoped-passed` / `dry-run-passed` / `framework-scoped-passed` with zero errors and zero outstanding obligations for the selected scope; `canClaimCompletion` stays `false` and never implies repository-wide completion. Report warnings and unexecuted checks accurately.

Distinguish the evidence for each requested outcome:

| Dimension | Evidence |
| --- | --- |
| Structure | Correct UID ownership, overwrite mapping, namespace coverage, extension signatures and clean validator gates. |
| Compilation | Standalone samples compile as displayed. Bound samples require valid displayed syntax and active retained regions in the compiled maintained source. |
| Execution | Exact command/source, prerequisites and observed process or test outcome. |
| Behavior | Source-backed expectation compared with an observation caused by the documented operation. Record expected-only, failed and verified claims separately. |
| Presentation | The lead, readable code, order, labels and expected output tell the same consumer story. |
| Run-action delivery | Matching fence, recipe, manifest and generated assets, paired controls and independent Native/Docker statuses. |

Unresolved behavioral defects keep the active repair incomplete even with green deterministic gates. If execution is unavailable, name the missing prerequisite and the claim that remains unverified. Inspect final status for scratch artifacts; run-action source such as `run-actions.settings.json` is a deliverable and may exist before the first manifest ([details](references/run-actions.md#what-belongs-in-the-repository)). Cleaning up an interim artifact is repair work and never a reason to stop independent work. Report the scope covered, relevant commands and results, and any remaining limitations.
