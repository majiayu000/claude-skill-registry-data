---
description: Use to add entries to the Unreleased section of CHANGELOG.md from recent commits or given text.
argument-hint: "[entry text]"
disable-model-invocation: true
allowed-tools: "read, edit, shell(git *)"
---

# Update changelog

1. Read `CHANGELOG.md` and `git log $(git describe --tags --abbrev=0)..HEAD --oneline`.
2. With an argument, add it under the right category in `## [Unreleased]`. Without one, draft entries from the commits and show the draft before writing:
   - `### Added`: `feat:` commits.
   - `### Changed`: `perf:`, and `ref:` that changes the API.
   - `### Fixed`: `fix:` commits.
   - `### Removed`: removed features.
3. Skip what users do not see (`chore:`, CI, refactors).
4. Entry format: imperative ("Add", not "Added"), code in backticks, under 100 characters, **BREAKING** before a breaking change. Link issues and PRs with the `[#N]: https://...` footnotes at the bottom.

Never edit released sections: `release.sh` writes them.
