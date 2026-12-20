---
name: mnc-library-first
description: 'Before writing code for a general problem (dates, parsing, retries, validation, auth, queues), find the most widely adopted, maintained library and use its docs. Anything built from scratch needs a written reason and the user''s yes, and is built as a separate module that could become its own library. Saved to .mnc/evidence/libraries.md.'
---

# Use proven libraries; build from scratch only with a reason

> Department: **Procurement** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Less code is less to test, secure and maintain. Popular libraries have had more eyes and more bug reports than anything written today.

## Procedure

1. List the general problems in the task that are not your product's own logic.
2. For each, check what the repo already depends on. Reuse it if it covers the need.
3. Otherwise compare candidates live:
   ```bash
   python3 scripts/libs.py search npm "<need>" --limit 8      # npm, crates
   python3 scripts/libs.py info pypi <name> <name>             # npm, pypi, crates, go
   ```
   Registry search ranks by words, not quality. Search with two or three wordings, then run `info` on the names the docs and the language's community use.
4. Pick by: adoption (downloads and dependents), a release in the last 12 months, a license the project allows, size and dependency count, open security issues (`mnc-supply-chain`). Then run `mnc-maintainer` so it fits the other versions.
5. Read its docs through `mnc-llms-txt` or `mnc-docs-version`, and build with its documented API.
6. Record each decision in `.mnc/evidence/libraries.md` (template in `templates/libraries.md`).

## Building from scratch

Allowed only when no library fits: wrong license, abandoned, too heavy for the need, or the need is small enough that a dependency costs more.

1. Write the reason in `libraries.md` and ask the user: "No library fits <need> because <reason>. Build a small module for it?"
2. Only after their yes, record it: `mnc event procurement design "from scratch approved: <module> - <reason>"`.
3. Build it as its own module:
   - its own folder (`libs/<name>/`, `packages/<name>/` or the language's equivalent);
   - a small public API in one entry file; everything else private;
   - no imports from the app; third-party imports listed in its README;
   - its own tests and a README with purpose, API, examples and limits (`mnc-tech-writer`).
4. Check it: `python3 scripts/isolation.py <module dir> --app-package <app package>`. It fails on imports that leave the module, imports of the app, a missing README or no tests.

## Rules

- Never vendor-copy a library's code to dodge a dependency. Depend on it, or write your own with approval.
- New dependencies follow the same yes rule as other installs: say what, why and the license, then wait for the user.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event procurement design "libraries chosen"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
