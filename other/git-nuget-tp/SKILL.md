---
name: git-nuget-tp
description: >
  Establish, migrate, validate, update or diagnose NuGet.org Trusted Publishing in GitHub Actions. Use for keyless NuGet releases, OIDC policy registration, workflow identity failures, publication recovery or trust drift. Preserve existing compliant workflows and repository conventions. Excludes package authoring and application deployment.
---

# Git NuGet Trusted Publishing

![Git NuGet Trusted Publishing](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/git-nuget-tp/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

For adoption or maintenance, discover → assess → make the smallest safe local edit → check again. For registration, diagnosis or validation alone stay read-only. Respect repository instructions, branch protections and authorization. Never trigger a release, tag, test push, credential revocation or remote write by implication.

## Trace the actual release

1. Inspect status, branch, remote names and sanitized GitHub identities (never echo embedded credentials), contribution rules, release docs and workflow files including .yaml. Resolve forks and the default branch with authorized `gh repo view OWNER/REPO --json nameWithOwner,defaultBranchRef`. Preserve the integration model, including PR-only integration where used.
2. Run `dnx Codebelt.Agentic.Cli --yes -- nuget-tp .` before and after changes (.NET 10+). Stdout is a JSON inventory. Exit 1 requests review, 2 means incomplete scan. If unavailable, continue manually and disclose it. This is triage. No findings never proves compliance.
3. Follow every jobs.*.uses, composite, script, matrix, condition, inherited permission and secret mapping through its exact ref. Inspect released manifests and tag commits via GitHub contents and tags APIs when authorized. Inventory stable and preview releases, alternate destinations and retry paths. The checker recognizes common literal push commands, NuGet/login and selected composites. Resolve expressions, aliases, wrappers and dynamic inputs separately. Never run untrusted project code or log credentials.
4. Match the pack command, project selection and release properties. For each trusted project run `dotnet msbuild PROJECT -p:Configuration=Release -getProperty:IsPackable,PackageId,PackageVersion` using actual overrides. Compare to the nuspec IDs and versions in the approved artifact when available. Resolve discrepancies before proposing scopes. Check public NuGet package owner lists per ID, including co-owners. Authors and prefixes do not establish ownership.
5. Read [registration and protection](registration.md). Compare evidence per destination, owner and effective workflow. Label facts, inferences and unknowns. Never turn denied access into an assertion of absence.

## Decide and edit

Classify each route. No intended NuGet.org deliverable means **not applicable**. A deliverable without publication is **not configured**. Static key or configured credentials mean **legacy authenticated publication**. Incomplete or unverified trust is **partially configured**. Contradictions or unsafe drift mean **misconfigured or drifted**. Only matching policy, protection and effective release evidence justify **correctly configured**. Leave compliant routes alone.

- Keep established workflow boundaries, branch rules, required checks, release ancestry and tag revalidation, version derivation (including MinVer), strong-name signing and validation. For a new route prefer release.yml and an existing protected release trigger. Without a trusted trigger or artifact producer, prepare a disabled proposal and identify what is missing. Never enable publication from arbitrary refs, PR content, untrusted workflow_run artifacts or editable dispatch inputs.
- Keep the job requesting NuGet credentials in the consuming repository. A cross-repository reusable publishing job fails the [server identity check](https://github.com/NuGet/NuGetGallery/issues/11000) even under the same owner. Move only that job locally, retaining needs, outputs, conditions, timeouts, concurrency and downstream behavior. Keep reusable builds. For same-repository calls verify job_workflow_ref and caller identity before registering. Prefer a direct local job when ambiguous.
- Grant id-token write only on jobs that require it, with minimum read scopes. Eliminate workflow-wide grants after accounting for other OIDC consumers. Every step in that job can request tokens. Minimize steps and avoid executing artifact code. Follow the repository’s vendor trust policy for actions and reusable workflows. Preserve floating version tags for trusted publishers. In this ecosystem these include GitHub, Microsoft (including NuGet and Azure), Google and first-party Codebelt actions. Verify the exact owner. Pin only untrusted references to verified full release commit SHAs with version comments. Reconcile checker suggestions with local trust rules. Inspect actual action inputs at the selected ref.
- Download one named immutable artifact from the verified run. Require digest mismatch failure, check trusted manifest hashes, exact package set, versions and signatures before login. Preserve symbols. Never rebuild or repack. Keep documentation, releases, images, other registries and their credentials independent.
- Preserve secure direct [NuGet/login](https://github.com/NuGet/login), local or third-party implementations. Prefer a reviewed composite where it removes duplication. For repositories standardizing on codebeltnet/nuget-push inspect its released action.yml first. Require explicit Trusted Publishing mode, profile, validated directory and matching source support. Replace login and push together. If missing, prepare the dependency separately, release it first, then update consumers. Never guess a tag or silently substitute an inline implementation.
- Where direct upstream use is appropriate, give NuGet/login an id and user from the protected profile setting. Bind its NUGET_API_KEY step output only to the next push step's environment. Require a nonempty key, quote shell variables, use dotnet nuget push against https://api.nuget.org/v3/index.json only. Reject source or exchange overrides, shell tracing, secret interpolation into scripts, public outputs, credential files, fallback keys and continue-on-error. Acquire immediately before push. Never forward credentials to another job.

## Verify and recover

Run available workflow lint, repository contract tests and the inventory again. Diff the effective job graph including validation, approval, artifact lineage and downstream gates. Check for duplicate pushes, stale inputs, missing settings and drift against the policy table. Simulate a second pass. Do not write reports into the checkout.

- For missing tokens check effective caller and job permissions, event and runner. For exchange 401 compare profile, membership, pending status, immutable repository IDs, filename and environment. For push rejection check expiry, destination, scopes and ID ownership. Never dump a JWT or request credentials for diagnosis.
- On interruption inventory each ID/version and symbols. Allow indexing time. Verify published content against approved provenance accounting for registry signing. Stop on mismatch or uncertain identity. Retry only missing content from the same retained artifact with fresh login and approval. Skip duplicates only with independent identity checks. Recheck all packages from a clean source before downstream promotion. Never delete or overwrite a version.
- Report one overview with before → after, edits, dependency/ref blockers, registration table, GitHub changes pending, human actions and readiness. Separate static checks, hosted exchange and verified publication by run and package. Mark unobserved stages unverified. Only after verified replacement propose removing obsolete bindings and separately authorized credential retirement.
