---
name: mnc-release
description: 'Prepare a release: semantic version, changelog from commits, release notes for users, SBOM, and the tag. Use when shipping a version of a library, app or service.'
---

# Release

> Department: **Review, release and memory** · Phase: `ship` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Decide the version with semantic versioning: breaking change = major, new feature = minor, fix = patch.
2. Changelog: from conventional commits with release-please or the repo's tool, then edit for humans.
3. Release notes: what changed for users, what they must do (migrations, config), known issues.
4. Attach the SBOM (`mnc-supply-chain`).
5. Tag and publish only after the user's yes.
6. Record version, notes and links in `.mnc/evidence/pipeline.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review ship "release prepared"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
