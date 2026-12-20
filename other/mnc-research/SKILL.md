---
name: mnc-research
description: 'Research docs, APIs, errors and prior art on the web with precise search operators, and log every source with its date in .mnc/evidence/references.md. Use when a fact must come from outside the repo. Scope: docs and code research only.'
---

# Research with precise search operators

> Department: **Research and learning** · Phase: `research` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Search operators ("Google dorks") make research fast and exact. Here they are used only to find documentation, code and known issues.

## Procedure

1. Search the repo first (`rg`, `git log -S`). Prior art in the repo beats the web.
2. For a library or framework question, start with its live llms.txt (`mnc-llms-txt`). Search the web for what it does not cover.
3. Write the question in one line, with the library and its exact version.
4. Search with operators. Useful patterns:

| Goal | Query pattern |
|---|---|
| Official docs only | `site:docs.example.com "exact phrase"` |
| A specific error | `"exact error message" site:github.com is:issue` |
| Recent answers | add `after:2026-01-01` or the tool's date filter |
| A file type | `filetype:md "migration guide" <library>` |
| A config example | `"<setting name>" filetype:yaml site:github.com` |
| Exclude noise | `-site:pinterest.com -site:medium.com` |
| A title match | `intitle:"release notes" <library> <version>` |

5. Open the pages themselves. Snippets are not sources.
6. Need two sources for anything the design relies on, one of them official.
7. Append to `.mnc/evidence/references.md`: claim, URL, date read, version it applies to.

## Scope

Research only docs, code, issues and public specs. Do not use operators to find people's personal data, exposed credentials, private admin pages or ways around a site's protections. If a result exposes such data by accident, do not open, store or repeat it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event research research "sources logged"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
