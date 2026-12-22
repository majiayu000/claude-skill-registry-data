---
name: dotnet-new-app-slnx
description: >
  Use when the user wants to scaffold a complete codebelt-style .NET application solution (`.slnx`) for Console, Web API, MVC, Razor, empty Web, or Worker hosts, with repository tooling and functional tests. Do not use for a quick throwaway project or application logic.
---

# .NET Application Solution Setup (Codebelt Conventions)

![.NET Application Solution Setup](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/dotnet-new-app-slnx/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

## Upstream Source

| Field | Value |
|-------|-------|
| **Repo** | `https://github.com/codebeltnet/agentic` |
| **Branch** | `main` |
| **Shared assets root** | `skills/dotnet-new-app-slnx/assets/shared` |
| **Raw base URL** | `https://raw.githubusercontent.com/codebeltnet/agentic/main/skills/dotnet-new-app-slnx/assets/shared` |
| **Asset manifest** | `assets/shared.manifest.json` |

Generate root `AGENTS.md` as the single, vendor-neutral agent-instruction source. Preserve its project-specific coding, testing, coverage, benchmarking, XML documentation, and `.bot/` guidance; do not generate a separate vendor-specific instruction file. Preserve the complete governance contract, including examples, rationale, benefits, alternatives, and applicability conditions. Do not summarize it; merge only duplicates that lose no information.

This metadata is the single source of truth for restoring any file the installer may have dropped. Use it immediately — do not spend cycles confirming absence multiple ways first.

Scaffold new .NET standalone application solutions following the codebeltnet engineering conventions — the same pattern used across [codebeltnet](https://github.com/codebeltnet). Produces a fully wired solution with CI pipeline, centralized build config, semantic versioning, code quality tooling, and proper folder structure.

> **CRITICAL:** All application projects **must** use the `Codebelt.Bootstrapper.*` framework — never vanilla `WebApplication.CreateBuilder()` or raw `Host.CreateDefaultBuilder()`. The bootstrapper provides a uniform, convention-driven `Program.cs` (and `Startup.cs` for classic hosting). The asset templates in `assets/app/` already wire this up correctly — **always copy from templates, never write Program.cs from scratch**.

> If a generated app fails because a bootstrapper type from the copied asset template does not resolve, first verify the copied template imports the correct `Codebelt.Bootstrapper.*` namespace and that the matching package reference is present. If the bootstrapper type still cannot be resolved, halt and report the template/package mismatch. Do **not** substitute vanilla .NET hosting code as a workaround.

## Scope

This skill produces a **complete solution scaffold** — project structure, build config, CI pipeline, governance docs, and bootstrapper-wired entry points. It does **not** generate application logic (endpoints, services, controllers, middleware). The scaffold is the foundation; the user adds their code on top.

Generate the scaffold **in the user's current working directory**. Do not create an extra top-level `{REPO_SLUG}` or `{SOLUTION_NAME}` folder unless the user explicitly asks for a nested output folder.

## Non-Negotiable Output Contract

The scaffold is incomplete unless it produces all required artifacts for the selected host types. These are not optional, and they must not be silently skipped:

- the solution file named `{SOLUTION_NAME}.slnx` with the original user-facing casing preserved
- the selected `src/` project or projects
- one functional test project per selected host type under `test/`
- `Directory.Build.props`
- `Directory.Packages.props`
- `testenvironments.json`
- root `global.json` selecting `Microsoft.Testing.Platform`
- the shared governance/docs assets copied from `assets/shared/`

If you cannot generate any required artifact from the documented templates and rules, halt and report the mismatch instead of improvising, omitting the file, or substituting a weaker fallback.

Treat the scaffold as a fidelity copy of the documented template set, not a "best effort" approximation. Do not cherry-pick only the files that seem important, and do not patch over structural problems by pushing configuration down into individual project files.

**When to use this skill:** The user wants a properly structured .NET solution from scratch — with conventions, CI, and tooling baked in from day one.

**When NOT to use this skill:** The user wants a quick, throwaway backend or a thin adapter layer. If the request is for a minimal placeholder (e.g. "just a basic API proxy"), do not invoke this skill — use standard .NET CLI tooling instead (`dotnet new web`) and let the user decide if they want to upgrade to a full scaffold later.

## Step 1: Collect Parameters

Read `FORMS.md` and collect all parameters by presenting each field to the user one at a time using the agent's native input mechanism when the host supports it. If the host does not render native form controls, follow the deterministic plain-text fallback defined in `FORMS.md` instead of improvising your own questioning style. Do not proceed to Step 2 until all required fields are collected and the user confirms the summary.

For fields that already present a recommended `default` or `computed_default`, treat a blank response as accepting that shown value. Do not get stuck in a clarification loop for `root_namespace`, `target_framework`, or any other defaultable field just because the user did not type over the recommended choice.

Consistency matters more than creativity during parameter collection. Do not paraphrase field prompts, merge questions, or switch interaction styles mid-flow.

Treat `Web` as the host family. When `Web` is selected, collect exactly one `web_variant`. If the user already said `web api`, `mvc`, `razor`, or `web app`, preselect the matching `web_variant` instead of asking them to repeat it.

If the user already said `console` or `worker`, preselect that host type and continue with the next unresolved field instead of re-asking `app_host_types`. In plain-text fallback mode, begin each step directly with the next `Field: <field-name>` block from `FORMS.md`; do not add extra conversational lead-ins between fields.

For `target_framework`, compute one quick-pick per generally supported non-preview `.NET` channel from `https://raw.githubusercontent.com/dotnet/core/refs/heads/main/release-notes/releases-index.json`, sorted newest to oldest before free text.

- Mark the newest supported LTS channel as the recommended choice
- Include every other supported LTS and STS channel as additional first-class choices
- Label each quick-pick with its support track so the user can choose knowingly

Filter to `.NET` entries whose `support-phase` is `active` or `maintenance`, exclude preview channels, and let the user choose any currently supported LTS or STS track.

For each selected host type, derive `{AppType}` as follows:

- `Console` host type → `{AppType} = Console`
- `Web` + `Empty Web` → `{AppType} = Web`
- `Web` + `Web API` → `{AppType} = Api`
- `Web` + `MVC` → `{AppType} = Mvc`
- `Web` + `Web App / Razor` → `{AppType} = WebApp`
- `Worker` host type → `{AppType} = Worker`

Use only one web-family variant per scaffold run. The solution may still include `Console` and/or `Worker` alongside that one web-family project.

## Step 2: Load the Variant Guide

Read `references/app.md` for the app-specific project structure, template file mapping, hosting patterns (Startup vs Minimal), `.slnx` format, and per-host-type NuGet packages.

## Step 3: Resolve Dynamic Dependency Versions

Before writing `Directory.Packages.props`, resolve every `*_VERSION` placeholder in that file to the latest stable listed compatible version for its matching package ID on NuGet.org.

When the .NET SDK is available, prefer the deterministic `resolve-package-versions` capability of the `Codebelt.Agentic.Cli` .NET tool over manual lookup. Run it as `dnx Codebelt.Agentic.Cli --yes -- resolve-package-versions --target-framework <TargetFramework> --template-path "<skill-root>/assets/shared/Directory.Packages.props"`, so it resolves the placeholders of this skill's own template. Its JSON on stdout supplies candidate versions for package placeholders, with `compatibility_status = provisional` and the requested `target_framework` on every entry, while progress, heartbeats, and warnings stream to stderr (or `--progress-file <path>` for buffering hosts). The `candidate_versions` array lists stable listed releases newest first. Inspect metadata and verify the combined scaffold as described below before accepting a version.

- Use the NuGet V3 service index at `https://api.nuget.org/v3/index.json` to discover the package metadata endpoints
- Use registration metadata to exclude unlisted and prerelease versions
- Resolve each package ID newest first. Check framework assets, dependency groups, and dependency ranges against every selected TFM of the projects that reference it. Check the ASP.NET Core runtime for ASP.NET Core packages. If a release is incompatible, try the next newest listed stable candidate before reporting that no compatible set exists.
- Never hardcode version numbers from stale examples, screenshots, or prior scaffolds
- `Directory.Packages.props` is the authoritative source of NuGet package versions for the generated app scaffold. Do **not** inline `Version=` attributes into `.csproj` files or `Directory.Build.props` as a workaround for restore or build issues.
- Never substitute remembered, example, or previously seen package versions when this lookup step is available. If the lookup step fails, halt and report it instead of guessing.

This includes shared and host-specific app packages such as:

- `Codebelt.Extensions.Xunit.App`
- `Microsoft.NET.Test.Sdk`
- `MinVer`
- `Codebelt.Coverlet.MTP`
- `Microsoft.Testing.Extensions.HangDump`
- `xunit.v3`
- `xunit.v3.runner.console`
- `xunit.runner.visualstudio`
- `Codebelt.Bootstrapper.Console`
- `Codebelt.Bootstrapper.Web`
- `Codebelt.Bootstrapper.Worker`
- `Microsoft.AspNetCore.OpenApi`
- `Microsoft.AspNetCore.Mvc.Razor.RuntimeCompilation`
- `Microsoft.Extensions.Hosting`

### Codebelt xUnit and native MTP test stack

Resolve `Codebelt.Extensions.Xunit.App`, `xunit.v3`, `xunit.v3.runner.console`, and `xunit.runner.visualstudio` to the latest stable listed versions that work together on the selected test TFMs. Consider releases across all major lines. Keep the template package IDs and check the resolved APIs and native MTP support. Restore and build the combined scaffold for every selected TFM.

Copy the shared root `global.json` with `test.runner = Microsoft.Testing.Platform`; `UseMicrosoftTestingPlatformRunner` alone does not select the SDK CLI. Use a generally supported, non-preview .NET SDK **10 or later** even when the application targets `net8.0` or `net9.0`. Verify the selected SDK with `dotnet --version` from the generated root. Keep an existing SDK pin and other `global.json` settings if generating into an existing repo; merge the runner setting and report incompatible SDK pins instead of silently replacing them.

The shared test-only ItemGroup owns the versionless references to `Codebelt.Coverlet.MTP` and `Microsoft.Testing.Extensions.HangDump`; versions belong in `Directory.Packages.props`. Do not add duplicate references to test `.csproj` files. Replace legacy `coverlet.collector`, `coverlet.msbuild` and `coverlet.MTP`; do not install Microsoft's coverage engine alongside Codebelt Coverlet. The coverage assembly and registration hook remain `coverlet.MTP.dll` and `Coverlet.MTP.TestingPlatformBuilderHook`, not the NuGet package ID.

Use Codebelt `ManagedApplicationFixture<TEntryPoint>` / `ManagedWebApplicationFixture<TEntryPoint>` with entrypoint-owned deferred startup. Do not generate the removed `BlockingManagedApplicationFixture<TEntryPoint>` or `BlockingManagedWebApplicationFixture<TEntryPoint>` types. Generate a deterministic host startup/response or service-resolution functional test for each selected host, rather than leaving a zero-test project.

## Step 4: Apply the Substitution Map

When copying template files, replace these placeholders in file contents:

| Placeholder | Value |
|-------------|-------|
| `{SOLUTION_NAME}` | Solution name (e.g. `PaymentService`) |
| `{ROOT_NAMESPACE}` | Root namespace prefix (e.g. `Acme`) |
| `{REPO_SLUG}` | Derived from solution name (lowercased, e.g. `PaymentService` → `paymentservice`) |
| `{TARGET_FRAMEWORK}` | e.g. `net10.0` (single target) |
| `{AppType}` | Per-host-type output suffix: `Console`, `Web`, `Api`, `Mvc`, `WebApp`, or `Worker` |
| `{UBUNTU_TESTRUNNER_TAG}` | Docker runner image tag derived from `{TARGET_FRAMEWORK}`, e.g. `codebeltnet/ubuntu-testrunner:10` |

For generated solution filenames, preserve the user-facing `{SOLUTION_NAME}` casing exactly. The solution file must be named `{SOLUTION_NAME}.slnx`, not `{REPO_SLUG}.slnx` and not any lowercased variant.

`Directory.Packages.props` also contains package-specific placeholders such as `{CODEBELT_BOOTSTRAPPER_WEB_VERSION}`, `{MICROSOFT_ASPNETCORE_OPENAPI_VERSION}`, `{MICROSOFT_ASPNETCORE_MVC_RAZOR_RUNTIMECOMPILATION_VERSION}`, `{MICROSOFT_EXTENSIONS_HOSTING_VERSION}`, and `{MICROSOFT_NET_TEST_SDK_VERSION}`. Resolve each of them from NuGet.org in Step 3 before writing the final file.

Keep `Directory.Packages.props` limited to packages that are actually referenced by the copied app and test templates for the selected host types, plus the shared `MinVer` package used for app versioning. Do not carry unused library-only or benchmark-only package versions into app scaffolds.

If restore/build fails, fix the central package management inputs instead of bypassing them. Do **not** replace centralized package versions with ad-hoc inline versions in generated project files.

`TargetFramework` belongs in the generated root `Directory.Build.props`, not in the generated app or test `.csproj` files. Do **not** "repair" framework resolution by adding `<TargetFramework>` to `src/**/*.csproj` or `test/**/*.csproj`; if framework resolution fails, fix the copied root build props or halt and report the mismatch.

After writing `Directory.Packages.props`, re-check the generated versions against the Step 3 lookup output before finalizing the scaffold. Do not assume an earlier guess was correct just because the project restores.

## Step 5: Generate All Files

When writing or changing Markdown in the scaffold, keep each prose paragraph and list item on one physical line regardless of length. Do not hard-wrap to a fixed column width; rely on editor soft wrapping, break lines only between Markdown structures, and rejoin unnecessary wraps in prose you touch.

Generate files in this order:

### 1. Copy shared templates
Copy every file from `assets/shared/` to the project root, preserving directory structure. Do **not** copy `assets/shared.manifest.json` — it is a skill-internal file used only for asset validation and restoration, and must never appear in a generated solution. Treat the **current working directory** as that project root. Apply placeholder substitution (Step 4) to all file contents during the copy.

Do this as a recursive, dotfile-aware copy. Hidden folders and files under `assets/shared/` are part of the scaffold and must not be skipped. In particular, copy `assets/shared/.bot/README.md` as a real file in the generated repo; do not replace it with a synthetic `.gitkeep` or placeholder note.

**Asset mismatch policy — pivot immediately to upstream.** The `npx skills add` installer silently strips dot-prefixed entries (`.bot/`, `.github/`, `.editorconfig`, `.gitattributes`, `.gitignore`). Do not spend time re-proving what is absent. The moment any entry from `assets/shared.manifest.json` is missing from the installed skill copy, run `dnx Codebelt.Agentic.Cli --yes -- restore-missing-shared-assets --skill-root "<skill-root>"` to fetch every missing file directly from the upstream repository in one step (progress and heartbeats stream to stderr, with optional `--progress-file <path>`), then continue. If the .NET SDK is unavailable, use the raw base URL in the **Upstream Source** table above to download each missing file manually. If upstream fetch fails, halt and report — do not substitute placeholders.

Do not selectively copy only "key" shared files. The intended output includes the complete shared asset inventory, including `.gitignore`, `.gitattributes`, `AGENTS.md`, `CHANGELOG.md`, `.github/`, and `.bot/`, in addition to the build and package-management files.

Exception: update `testenvironments.json` with the derived `{UBUNTU_TESTRUNNER_TAG}` instead of leaving a hardcoded runner image tag in place. Keep the `WSL-Ubuntu` entry and use the Docker major-tag convention documented for the shared Ubuntu test runner images.

`testenvironments.json` is a required shared scaffold asset. Do **not** silently omit it. If you cannot generate it from the shared template plus `{UBUNTU_TESTRUNNER_TAG}`, halt and report the mismatch instead of skipping the file.

Exception: if the user selected multiple host types, rewrite the root `README.md` running section and `.github/CONTRIBUTING.md` test command examples to list one concrete command per generated host/test project instead of leaving a single `{AppType}` placeholder example.

### 2. Copy app `Directory.Build.props`
Copy `assets/app/Directory.Build.props` to the project root, applying placeholder substitution.

### 3. Generate app-specific files
Follow the variant guide (Step 2) for the remaining files. **Do not write these files from scratch** — use the asset templates in `assets/app/` as the source of truth:

- **`.csproj` files** → copy from `assets/app/{type}.csproj` for Console and Worker, or from the selected web variant asset (`assets/app/web.csproj`, `assets/app/web-api.csproj`, `assets/app/web-mvc.csproj`, or `assets/app/webapp.csproj`)
- **`Program.cs`** → copy from the matching asset folder's `Program.minimal.cs` (Minimal pattern) or `Program.startup.cs` (Startup pattern)
- **`Startup.cs`** → copy from the matching asset folder's `Startup.cs` (Startup pattern only)
- **`Worker.cs`** → copy from `assets/app/worker/Worker.cs` whenever generating a Worker host type
- **MVC starter UI** → copy `Controllers/` plus `Views/` from `assets/app/web-mvc/` whenever generating the MVC variant
- **Razor starter UI** → copy `Pages/` from `assets/app/webapp/` whenever generating the Web App / Razor variant
- **Test `.csproj`** → copy from `assets/app/test.csproj`

Apply placeholder substitution (Step 4) to all copied files. The user's business logic, endpoints, and service registrations go into `Startup.cs` (Startup pattern), the `Program.cs` configure methods (Minimal pattern), the MVC controller/view starter, the Razor Pages starter, or the default `Worker.cs` loop for Worker services — but the bootstrapper base classes must remain intact.

Generate the `.slnx` solution file and functional test project structure per the variant guide.

The `.slnx` file is required even for single-host scaffolds. Do not skip it just because the generated solution only contains one `src/` project and one `test/` project.

## Step 6: Post-Generation Checklist

After generating, verify:

- [ ] `.slnx` references all generated src/ and test/ projects
- [ ] The generated solution filename is `{SOLUTION_NAME}.slnx` with the original user-facing casing preserved
- [ ] Every file listed in `assets/shared.manifest.json` exists in the generated repo at its declared relative path (this covers all dotfiles and dotfolders)
- [ ] If any manifest entry was absent from the installed skill copy, `dnx Codebelt.Agentic.Cli --yes -- restore-missing-shared-assets --skill-root "<skill-root>"` was run (or files were fetched manually from the upstream raw URL) — not diagnosed iteratively
- [ ] `Directory.Packages.props` lists all `<PackageReference>` packages used in the solution (including host-type-specific packages)
- [ ] `Directory.Packages.props` contains concrete version numbers with no unresolved `*_VERSION` placeholders
- [ ] No generated `.csproj` file or `Directory.Build.props` contains ad-hoc inline `Version=` attributes for packages that are supposed to be centrally managed by `Directory.Packages.props`
- [ ] No generated app or test `.csproj` file introduces `<TargetFramework>`; framework selection stays centralized in the generated root `Directory.Build.props`
- [ ] `.github/workflows/pr.yml` and `.github/workflows/verify.yml` keep the app-only verification topology (build, test, and quality gate without NuGet publication or DocFX deployment) and pass `dnx Codebelt.Agentic.Cli --yes -- validate-workflows --repo-root "<repo-root>"` with zero violations
- [ ] Root governance docs exist: `README.md`, `CHANGELOG.md`, `.github/CODE_OF_CONDUCT.md`, `.github/CONTRIBUTING.md`
- [ ] Authored Markdown paragraphs and list items have no fixed-width hard wraps
- [ ] `.editorconfig` is present with file-scoped namespace enforcement
- [ ] Root `AGENTS.md` is the single generated agent-instruction source, covering `.bot/`, coding standards, test conventions, code coverage, benchmarking, and XML documentation
- [ ] `.bot/` folder exists and is listed in `.gitignore`
- [ ] `.bot/README.md` exists in the generated repo and came from the shared asset template
- [ ] `testenvironments.json` uses the major-tag `codebeltnet/ubuntu-testrunner:{major}` convention for the selected target framework
- [ ] No manifest entries were silently skipped; if the restore script reported failures, generation was halted rather than continuing with incomplete shared assets
- [ ] Correct hosting pattern files generated (`Program.cs` only for Minimal, `Program.cs` + `Startup.cs` for Startup)
- [ ] `Web API` is the default `web_variant` when the user asked for a generic `Web` app
- [ ] `Empty Web` uses the `Web` suffix, `Web API` uses `Api`, `MVC` uses `Mvc`, and `Web App / Razor` uses `WebApp`
- [ ] MVC and Razor variants include their starter UI assets
- [ ] Worker projects include `Worker.cs`
- [ ] `global.json` selects `Microsoft.Testing.Platform` and the selected SDK is generally supported, non-preview .NET 10 or later
- [ ] The latest compatible Codebelt and xUnit test packages restore together for every selected test TFM
- [ ] Each functional test project discovers and passes at least one actual host-behavior test
- [ ] Run `dotnet build -c Release`, then one `dotnet test --project <test-project> --framework <tfm> -c Release --results-directory <results> -- --report-xunit-trx --coverlet --coverlet-output-format opencover` per project/TFM; verify nonempty TRX and OpenCover artifacts, coverage of the application's executed code, and `--hangdump` options in runner help
- [ ] Existing CI reusable-workflow/action refs support native MTP, OpenCover output and matching upload globs; preserve the caller pipeline rather than copying another repository's jobs or duplicating extension arguments supplied by the shared action

If the scaffold is generated outside a git-initialized and tagged repository, expect MinVer to report a placeholder pre-release version such as `0.0.0-alpha.0` until the user initializes git and adds a version tag. Treat that as expected bootstrap state, not as a reason to remove MinVer or change the generated versioning setup.

Summarize what was generated, note any manual steps, and mention the expected MinVer bootstrap behavior when the scaffold was created outside an initialized/tagged git repo.
