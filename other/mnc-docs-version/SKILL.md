---
name: mnc-docs-version
description: 'Find the documentation for the exact version of a library or tool the repo uses, before writing code against it. Use before using any API you have not used in this repo, or when an error suggests a version mismatch.'
---

# Read the docs for the installed version

> Department: **Research and learning** · Phase: `research` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Models remember old APIs. The repo pins a version. Use that one.

## Procedure

1. Find the installed version:
   - Node: `npm ls <pkg>` or the lockfile;
   - Python: `pip show <pkg>` or `uv pip show <pkg>`;
   - Go: `go list -m <module>`;
   - Rust: `cargo tree -i <crate>`;
   - CLI tools: `<tool> --version`, or `tools/versions.json` for MNC's own kit.
2. Open the docs for that version (versioned docs URL, the tag on GitHub, or the package's README at that tag).
3. Read the changelog between the version you remember and the installed one for breaking changes.
4. Note the version and URL in `.mnc/evidence/references.md`.

## Rules

- If the docs and your memory disagree, the docs win.
- If no versioned docs exist, read the source at the installed tag.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event research research "version checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
