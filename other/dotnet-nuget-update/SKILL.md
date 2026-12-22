---
name: dotnet-nuget-update
description: >
  Use when the user wants to update, audit, or check NuGet package dependencies
  in a .NET repository. Handles both central package management
  (Directory.Packages.props) and project-level PackageReference. Invoke as
  "dotnet-nuget-update" for interactive normal mode (auto-applies patch/minor,
  asks about majors) or "dotnet-nuget-update yolo" for silent patch/minor-only
  mode. Use any time packages need updating, versions need auditing, or the
  user asks about outdated dependencies.
---

# .NET NuGet Update

![.NET NuGet Update](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/dotnet-nuget-update/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

Use this skill when a .NET repository needs a complete dependency audit or a controlled package update pass.

## Start with the audit, not intuition

Your first deterministic step is:

```text
dnx Codebelt.Agentic.Cli --yes -- nuget-update audit "<repo-root>"
```

The tool is the `Codebelt.Agentic.Cli` .NET tool, run through `dnx`; it needs the .NET 10 SDK or later and acquires the package from NuGet on first run. Its JSON result is the only thing on stdout; progress, heartbeats and errors go to stderr. Exit code 0 means the command finished, 1 that it failed, and 2 that it was called wrongly.

For yolo runs, keep the default bounded fan-out (`--max-parallel 8`, and `--timeout-seconds 15` for each feed read) unless the feed or repository imposes a stricter limit; for a rate-limited private feed, use `--max-parallel 1`. Do not resolve package IDs one at a time. All independent NuGet index requests should be issued through the audit's batch lookup; only declaration classification and file edits remain ordered.

Use the `audit` command to enumerate every declaration before touching anything. The skill is complete only when every declared package version is accounted for.

The commands of the `nuget-update` capability do the mechanical work:

- `audit <repo-root>` enumerates and classifies each declaration.
- `graph <repo-root>` exposes the central-package condition graph.
- `target-frameworks <repo-root>` exposes the repository TFM matrix.
- `resolve <package-id>` and `compare <version-a> <version-b>` investigate one package or version pair.
- `apply <repo-root> --updates <json>` performs the minimal structural edit.
- `update <repo-root> --yolo` (or `--apply-auto`) keeps the audit, in-memory safe-update plan, and structural apply in one command for yolo or attended auto-update runs.
- `sources [<repo-root>]` shows configured package feeds without exposing secrets.

`--help` lists every option. The agent orchestrates. The tool owns the deterministic enumeration, comparison, and file edits. Dependency audits deduplicate package IDs and resolve independent NuGet version indexes with bounded parallel lookups (default concurrency: 8); repeated conditional declarations reuse the same response. Results are merged in declaration/source order, so concurrency changes elapsed time, not audit semantics. Network lookups use a bounded timeout and record failures as unresolved rows rather than retrying indefinitely.

## Two modes

### Normal mode

Normal mode is for an attended update run.

1. Audit the whole graph first, using the audit's deduplicated bounded-parallel feed lookup.
2. Auto-apply only `revision`, `patch`, `minor`, and same-major `prerelease` steps.
3. Do not interrupt the user for each package.
4. Batch all `major` candidates into one approval question after the full audit is complete.
5. Preserve any deliberately held pins and explain why they were held.

### Yolo mode

Yolo mode means no approval prompts, not broader authority.

1. Audit the whole graph first, using the audit's deduplicated bounded-parallel feed lookup.
2. Auto-apply only `revision`, `patch`, `minor`, and same-major `prerelease` steps.
3. Hold all `major` candidates.
4. Report the held majors explicitly at the end.

Yolo never means “apply majors silently,” and it never means commit or push anything.

## The complete-audit invariant

The audit is not optional scaffolding. It is the work list.

For every run, ensure the summary closes:

- `declared`
- `current`
- `auto`
- `approval`
- `unresolved`

The invariant is:

```text
current + auto + approval + unresolved == declared
```

Do not report the repository as updated unless every declaration is in exactly one bucket. A package that appears under two different conditions is two declarations and must produce two audit rows.

## TFM-band rule

Conditional central package graphs are load-bearing. Never flatten them.

If a declaration lives under a modern .NET TFM condition and its pinned major matches that band, keep resolution inside that band.

Examples:

- `$(TargetFramework.StartsWith('net9'))` + `Microsoft.Extensions.Logging` `9.0.0` → resolve within `9.x`
- `$(TargetFramework.StartsWith('net10'))` + `Microsoft.EntityFrameworkCore` `10.0.0` → resolve within `10.x`
- `$(TargetFramework.StartsWith('net9'))` + `Asp.Versioning.Http` `8.1.0` → no band restriction, because package major `8` does not match band `9`
- `$(TargetFramework.StartsWith('net10')) OR $(TargetFramework.StartsWith('net11'))` + `10.0.0` → resolve within `10.x`, because `10` is one of the declared bands and matches the pinned major

The band rule is a compatibility safeguard, not a guess about package policy.

## Stable versus prerelease intent

Infer package intent from the pin unless the user asks for something else.

- If the pinned version is stable, prefer stable candidates only.
- If the pinned version is prerelease, allow prerelease candidates for that package.
- If the caller explicitly requests prerelease review, use `--include-prerelease`.
- Same-major prerelease movement is an `auto` class, not an approval class.

That means `1.0.0-rc.1` → `1.0.0-rc.2` is a `prerelease` bump and may be auto-applied, while `13.0.3` → `14.0.0` remains `approval`.

## History first: comments and past decisions

Before changing a held or surprising pin, inspect its context.

1. Read the adjacent XML comment through the audit `note` field.
2. Treat comments as maintainer intent, not decoration.
3. Review file or repository history when the pin looks deliberate or compatibility-sensitive.
4. If an `auto` candidate has a note, pause and read it before applying the update.

A version comparison can tell you what is newer. It cannot tell you why a repository deliberately stayed behind.

## Structural editing only

NuGet props files and project files are structured XML, so edit them structurally and minimally.

Use `update <repo-root> --yolo` for a yolo update pass. It applies only safe auto candidates without prompting, holds note-bearing auto candidates for review, holds majors, and reports unresolved rows. Use `--dry-run` to inspect the structural apply plan without writing. For manual or targeted edits, use `apply` to update only the targeted declaration; pass the audit row's `id`, `condition`, `sourceFile`, `from` and `to` as a JSON list with `--updates`, or in a file with `--updates-file`. Preserve:

- conditions and item-group boundaries,
- comments and blank lines,
- package ordering,
- indentation,
- encoding,
- existing line endings.

Do not rewrite the file wholesale. Change only the relevant `Version` attribute or project-level `<PackageReference Version="...">` value.

## Central package management and project-level references

Handle both repository styles.

### Central package management

When `Directory.Packages.props` exists:

- inspect it with `graph`,
- audit it with `audit`,
- apply updates through `apply`.

### Project-level package references

When the repository does not use central package management:

- audit explicit project-level `PackageReference` versions,
- update only the affected `.csproj` files,
- preserve unrelated project content.

Do not invent central package management for a repository that does not already use it.

## Dirty working trees and conflicts

Treat in-place dependency work as a surgical edit in a potentially dirty repository.

- Do not overwrite a declaration whose current file value no longer matches the audited `from` version.
- If `apply` reports `conflict`, stop and report it instead of guessing.
- Leave unrelated dirty files alone.
- Re-run the audit after applying updates when the repository state changed materially.

A conflict is evidence that the file changed after the audit. Respect that evidence.

## Validation

Prefer the smallest deterministic validation that proves the update is safe.

1. Discover target frameworks with `target-frameworks <repo-root>`.
   The static scanner resolves project properties through the nearest Directory.Build.props/targets and recursive explicit imports. It inventories declarations without evaluating MSBuild conditions or SDK imports; verify conditional results and unresolved tokens with project-specific MSBuild evaluation before selecting validation commands.
2. If source selection matters, inspect feeds with `sources <repo-root>`.
3. Run the narrowest restore, build, or test command that covers the affected projects and target frameworks.
4. If the repository already has a targeted test or validation command, use it rather than inventing one.

If no code changed because every declaration was already current, say so and report the audit summary anyway.

## Reporting

The final report must contain:

1. Repository path and whether it used central or project-level package management.
2. Audit summary with `declared/current/auto/approval/unresolved` counts.
3. Every package actually updated, including condition or file context.
4. Every major candidate held for approval or yolo holdback.
5. Every unresolved package.
6. Every note-bearing declaration that was held or required human review.
7. Validation commands run and their outcomes.
8. Any conflicts or manual follow-up required.

If nothing changed, say that explicitly and still include the complete audit summary.
