---
name: mnc-languages
description: 'Pick the right playbook for the repo''s language: official docs, formatter, linter, type checker, test runner, package manager, doc-comment style and idioms. Covers TypeScript and JavaScript, Python, Go, Rust, Java and Kotlin, C# and .NET, Swift, Dart and Flutter, Ruby, PHP. Use at the start of work in a language, and before choosing tools for a new project.'
---

# Per-language playbooks

> Department: **Research and learning** · Phase: `research` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Each file in `references/` is a short playbook for one language: where the official docs live, the standard tools, the doc-comment style and the mistakes models make most. Load only the one you need.

| Language | Playbook |
|---|---|
| TypeScript and JavaScript | `references/typescript.md` |
| Python | `references/python.md` |
| Go | `references/go.md` |
| Rust | `references/rust.md` |
| Java and Kotlin | `references/jvm.md` |
| C# and .NET | `references/dotnet.md` |
| Swift | `references/swift.md` |
| Dart and Flutter | `references/dart.md` |
| Ruby | `references/ruby.md` |
| PHP | `references/php.md` |

## Procedure

1. Detect the language from the manifests: `package.json`, `pyproject.toml` or `requirements*.txt`, `go.mod`, `Cargo.toml`, `pom.xml` or `build.gradle*`, `*.csproj`, `Package.swift`, `pubspec.yaml`, `Gemfile`, `composer.json`.
2. Open its playbook. Use the tools the repo already has. The playbook's tools are for new projects or gaps.
3. Fetch the live docs for the language and its main framework with `mnc-llms-txt`. The playbook says which sites were checked for an llms.txt and when.
4. Before adding a dependency, run `mnc-library-first`, then `mnc-maintainer`.
5. Missing language? Write a playbook in the same shape with `mnc-skill-smith` and keep it in `~/.mnc/vendor/research/`.

## Rules

- The repo's own config (lint rules, formatter settings, version pins) beats the playbook.
- Write code the way the language's community writes it, not the way another language would.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event research research "playbook read"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
