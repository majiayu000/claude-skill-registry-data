---
name: powershell-scripts
description: Conventions for PowerShell scripts (.ps1, .psm1). Use when writing or changing PowerShell in a repository.
---

# PowerShell scripts

1. Read AGENTS.md and README first: their rules win over this list.
2. Use `Set-StrictMode -Version Latest` and `$ErrorActionPreference = 'Stop'` in scripts; quote paths; no aliases in committed code.
3. When the repository has a `PSScriptAnalyzerSettings.psd1`, run `Invoke-ScriptAnalyzer -Path . -Recurse -Settings PSScriptAnalyzerSettings.psd1` and fix findings.
4. No secrets, tokens or user paths in scripts; read them from the environment or a prompt.
5. Destructive operations (delete, overwrite) need `-WhatIf` support or an explicit confirmation.
