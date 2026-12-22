---
name: repo-map
description: Orients the agent in the repository layout. Use at the start of a task, or when unsure where code, tests or documentation live.
---

# Repository map

1. Read the repository's AGENTS.md (or CLAUDE.md) and README first: their layout and commands win over anything inferred.
2. List the top level and identify the build manifest (`Cargo.toml`, `package.json`, `pyproject.toml`, `go.mod`, `*.sln`, `*.slnx`, `composer.json`, `build.gradle`...), the source folders, the tests and the documentation.
3. Read the CI workflows (`.github/workflows/` or equivalent): they show the real build, test and release commands and the platforms that matter.
4. Find the entry points (main, CLI, server routes, exported API) and follow one path through before changing anything.
5. Note generated or vendored folders (build output, `node_modules`, lockfiles) and do not edit them by hand.
6. Prefer the patterns of neighbouring files over new ones. If the layout is undocumented and the owner agrees, add it to AGENTS.md rather than to this skill.
