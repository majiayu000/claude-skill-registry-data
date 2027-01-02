---
name: changelog
description: Use when the user says "/ecx:changelog", "/changelog", "draft release notes", "what shipped since the last release", or "update the changelog".
---

# /ecx:changelog

Let a changelog tool build the structure; the model only checks and rewords it.

1. Identify the requested release or revision range. When no start is supplied, select the latest relevant release tag reachable from the requested head. Report the chosen refs and resolve any ambiguity before claiming a release range.
2. Use the repo's own release tool when it has one: a `.changeset/` folder (changesets), `release-please-config.json` (release-please) or a semantic-release config. Tell the user which one and draft in its format, or stop if it writes the changelog itself.
3. Otherwise, if `git cliff` is installed, generate the draft from history: `git cliff <start>..<end> --unreleased` (it uses the repo's `cliff.toml`, or its conventional-commit default when there is none). If it is not installed, read `git log <start>..<end>` yourself.
4. Check every entry against the diffs: drop internal churn, merge duplicate commits, and inspect diffs for ambiguous messages. Identify changes with user-visible effects, compatibility implications or required action. When checking ECX handoffs or reviews, confirm each claim against the diff in the selected range.
5. Group concise entries by the repo's changelog convention. Name flags, migrations and default behavior changes precisely. Include relevant PR links when verified and group duplicate commits describing the same change.
6. Return a draft. Edit the changelog file only when asked to update it. Tagging or publishing a release requires separate authorization.

## Output

```markdown
## <version or Unreleased>
Range: <start>..<end>

### Added
- <new behavior>

### Changed
- <changed behavior and any action needed>

### Fixed
- <bug corrected and visible effect>
```

Omit empty headings. Put upgrade steps in a separate section if necessary.

## Rules

- Include only changes within the verified range. Exclude routine internal churn unless material to users.
- Use public-safe language and avoid copying internal agent-mail text.
- Keep draft and shipped changes clearly labeled.
