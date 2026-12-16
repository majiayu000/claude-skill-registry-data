---
name: deid
description: "Find one person's or one organization's data leaked into a shared repository, folder or artifact, using needles built from that owner's own records (names in every script, handles, emails, phone numbers, addresses, account and client ids), replace each hit with a role or placeholder that keeps the artifact working, and scan git history read-only for the commits that still carry them. Use when a public or shared repository, a template, a fixture set, docs or a deliverable may hold an operator's, a client's or a teammate's personal or business data, when someone asks to de-identify, anonymize, scrub or depersonalize an artifact, before publishing or open-sourcing a repository, or when a person's data must leave a codebase every operator runs."
---
Find one owner's data in a shared artifact with needles built from that owner's records, replace each hit with the role it plays, and report which commits still carry it.

## Goal & Workflow
Keep working trees free of one named owner's data using a replayable decision file while keeping the artifact functional, and scan git history read-only. Never widen target or owner.
1. **Pin artifact & owner:** run once per named owner.
2. **Build needles:** read owner records read-only and write JSON array `[{ "label": "...", "value": "...", "ci": true, "regex": true }]` (`ci`/`regex` optional; unique kind-based labels like `client-phone` never containing values; cover all scripts/spellings/cases/formats; values <3 chars need bounded regex). Store outside artifact or under gitignored local name.
3. **Scan working tree:** from this skill's folder run `node scripts/deid.mjs scan <root> --needles <file> [--decisions <file>] [--no-git] [--json]` (`0` clean, `3` hits, `2` usage/needle error; non-UTF-8 reported without line and never rewritten).
4. **Judge & record decisions:** keep owner-published public values with reason; replace prose hits with role nouns; replace code/test/fixture hits with shape-matching synthetic placeholders passing assertions. Write decision JSON `[{ "needle": "<label>", "replace": "..." | "keep": "<reason>", "paths": ["..."] }]` (first match wins, scoped rules first; replacements cannot carry needles) beside needle file.
5. **Report severity & Apply:** report data categories and label counts before mutating, then run `node scripts/deid.mjs apply <root> --needles <file> --decisions <file> [--json]` until `scan --decisions` exits `0`, and run artifact tests (fix test failures in decisions file, never by hand).
6. **Scan history read-only & Hand off:** run `node scripts/deid.mjs history <root> --needles <file> [--decisions <file>] [--rev <rev>]... [--json]` (`0` clean, `3` hits). Report working-tree changes/keeps/open hits, tell the person to run `/re0-git` for commit messages, and present the owner-only decision for past file contents (history rewrite + force push across refs/caches/forks, or repo recreation) without executing it.

## Rules & Verification
- Never leak needle values in outputs, labels, keep reasons, paths, commits, or artifacts; read-only on owner records; mutate tree only via `apply` + decision file; synthetic/role replacements only; history stays read-only; non-UTF-8 left for person; no-hit runs change nothing.
- Confirm: `scan --decisions` exits `0` and artifact tests pass; zero needle values emitted; every `keep` has a reason; history reported with `/re0-git` and owner content-rewrite handoffs; if script changed, junction/symlink CLI tests pass.
