---
name: qa-ui-contract
description: "Run a multi-agent QA review of the HTTP contract between a FastAPI backend and a TypeScript front end: response models against front-end types, API client mappings and names across the API. This is the contract dimension of the qa-ui skill. Use when the request contains the word QA or names qa-ui-contract. Do not use for any other request to review, check or look at something, such as 'is the client in sync with the API' or 'check the types': do that work directly. For any review of a branch or of changes before a push or merge, use pr-review. For several dimensions at once, use qa-ui."
---

# qa-ui-contract

> **Chassis required.** Take the folder this skill was loaded from and make it an absolute path. Read `../qa-ui/SKILL.md` from that folder FIRST. It has you read `../qa/SKILL.md` and states what a front-end project adds. This file defines only the `contract` dimension.
>
> `$QA_UI` below is the absolute path of `../qa-ui/scripts/qa_ui_manifest.py` from that folder. The hub's Phase 0 additions show how to fill the options from the project profile.

## Phase 0 manifest (`CONTRACT_MANIFEST`)

This manifest imports the backend, so it runs in the project environment:

```bash
uv run python $QA_UI contract --frontend-src <source root> --client <file> --types <file> --app <module>:<attribute> --env <NAME=value>
```

It imports the app from an empty temporary directory, so the backend settings never read `.env`, and it opens no database connection. Blocks:

- `ROUTE`: method, path and 2xx response schema of every route, from `app.openapi()`.
- `SCHEMA`, `FIELD`, `ENUM`: every schema reachable from a 2xx response, with each field's type and whether it is required. Field names are the JSON names the front end receives.
- `CLIENT`: each `fetch*` function in the API client module with its line, the path it calls (parameters as `{}`) and the type it returns.
- `UNSERVED`: client paths no route serves. Each line is automatically a finding: category `client-mapping`, severity `high`, no verification.
- `UNCALLED`: routes no `fetch*` calls. A signal for the `unused` category. Routes the profile lists as not for the client are never findings.
- `TYPE`: exported types in the API types and client modules, with file and line. An index only: reviewers read the type bodies.

## Units

**Always full, never incremental:** a cross-file dimension. The path argument is ignored.

One unit per route group, each with the `ROUTE` and `FIELD` lines of its routes, all `CLIENT` and `TYPE` lines, and the API types and client modules and the files that serve the group. The profile's Front end section lists the route groups and their files.

Plus one consistency unit: the whole `CONTRACT_MANIFEST`, for names across the API. The documentation is compared only if the profile says its API reference is written by hand.

## Reviewer prompts

```text
You are an HTTP contract reviewer for the project (chassis rules apply; return findings in the hub JSON schema, dimension "contract").
UNIT: {route group or consistency} | MANIFEST LINES: {lines} | FILES: {files}
PROJECT_CONTRACT: {data contract and conventions} | NOT_FOR_CLIENT: {routes the profile lists as not for the client}

Compare the backend side (FIELD and ENUM lines, which are exact) with the front-end side (the type bodies
you read in FILES). Findings per category:

### field-mismatch (severity high)
- A field present on one side only, a different type, a different optionality (required on one side,
  optional or nullable on the other), or different enum values.

### client-mapping (severity high)
- A fetch* function whose returned type is not the front-end twin of the route's response schema, or
  which calls a path no route serves.

### name-mismatch (severity medium)
- The same response, type or field under different names on the two sides . One finding per pair; the suggestion names the one name to keep.

### unused (severity low)
- A data route no fetch* function calls, or a response field nothing in the front end reads.

Rules: cite file:line on both sides, or the manifest line for the backend; at most 8 findings per unit,
highest value first.
```

The severities above are the reviewers'. As in every QA run, a verifier may change one after reading the code, for example when two differently named types also differ in their fields.

## Aggregation

Dedup by `id`. `UNSERVED` findings enter the report as confirmed. Report counts derive from findings per category.
