---
name: changelog
description: Use when the user says "/changelog", "draft release notes", "what shipped since the last release", or "update the changelog".
---

# /changelog

1. Identify the requested release or revision range. When no start is supplied, select the latest relevant release tag reachable from the requested head. Report the chosen refs and resolve any ambiguity before claiming a release range.
2. Read the commit log and inspect diffs for ambiguous messages. Identify changes with user-visible effects, compatibility implications or required action. When checking ECX handoffs or reviews, confirm each claim against the diff in the selected range.
3. Group concise entries by the repo's changelog convention. Name flags, migrations and default behavior changes precisely. Include relevant PR links when verified and group duplicate commits describing the same change.
4. Return a draft. Edit the changelog file only when asked to update it. Tagging or publishing a release requires separate authorization.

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
