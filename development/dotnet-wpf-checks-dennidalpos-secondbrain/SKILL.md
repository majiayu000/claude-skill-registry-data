---
name: dotnet-wpf-checks
description: Builds and tests a .NET / WPF solution (.sln, .slnx, .csproj). Use in repositories with a .sln, .slnx or .csproj before committing C# changes.
---

# .NET / WPF checks

1. Read the repository's AGENTS.md and README first: their commands win over this list.
2. .NET 10 and later create `.slnx` solutions by default; do not convert between formats unless asked. From the solution folder run `dotnet build -c Release` and, when a test project exists, `dotnet test -c Release --no-build`.
3. Respect `Directory.Build.props`, `Directory.Packages.props` (central package versions) and analyzer settings; do not add a package version in a .csproj when versions are central.
4. WPF: keep UI work on the UI thread, bindings in XAML, no logic in code-behind that a view model can hold. Warnings are findings: fix them, do not suppress them.
5. Report what built, what ran, and what could not run (for example Windows-only parts on another OS).
