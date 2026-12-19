---
name: rea
description: "Reverse-engineer binaries and application packages (ELF, PE, Mach-O, APK, IPA, HAP, WASM, ZIP/JAR containers, JavaScript bundles) through the rea MCP server running on the host. Invoke when a task needs static analysis of a compiled or packaged target: embedded secrets, hardcoded endpoints, native library review, string and constant extraction, managed code structure, or deobfuscation."
mcps: rea
---

# rea: binary and application reverse engineering

In OpenCode, rea tools are exposed as `tools.rea.*` via Code Mode configured in OpenCode as server `rea` (local rea-agents 7.0.0 MCP server, 274 tools, host paths) — confirm it is connected with `opencode mcp list`. Discover signatures with `search()` (e.g. `rea open_binary`, `rea strings`) and use the tool that directly answers the question; do not enumerate the whole catalog.

> **7.0 delivery budget:** tools with a `detail` selector return a compact summary (32 KiB default) and keep the complete result as retained Evidence. When you need the full inline result, pass `detail: "complete"`; otherwise follow the returned `delivery.next` pointer to page it. Don't treat a truncated summary as the whole finding.

## 1. File paths

rea opens files on the host filesystem, and OpenCode agents also run on the host, so pass real host paths directly (absolute, e.g. under your task working directory). Do not rewrite paths between container and host views — there is no container in this workflow. Verify the file exists on your side (`ls`) before opening it with rea.

## 2. Session lifecycle

1. `open_binary` with `path` (host path). For native binaries (ELF, PE, Mach-O) set `provider_id: "ghidra"`; if the error lists candidate provider ids, retry with one of them. Packages and bundles (APK, IPA, HAP, zip, JAR, wasm, JavaScript) need no provider.
2. Run analysis tools (`search_strings`, `list_strings`, `search_procedures`, `inspect_native_*`, `project_managed_application_graph`, family-specific graph tools, ...). Results are Evidence objects: they carry an evidence id, a normalized result, and a limitations section. Record anything task-relevant as facts in the knowledge graph and cite the evidence id in findings.
3. `close_binary` when done. One open target per session; close before opening another. Never leave a binary open at the end of a run.

## 3. What to use it for (authorized targets only)

- Client-side artifacts fetched from an in-scope target: mobile apps (APK, IPA, HAP), desktop binaries, Electron app archives, obfuscated JavaScript bundles, wasm modules.
- Embedded secrets and configuration: API keys, tokens, endpoints, debug flags, test accounts (`search_strings` with patterns like `key`, `token`, `secret`, `password`, `http`, base64 blobs).
- Fingerprinting: sha256 and component inventories identify the exact build and its third-party libraries.
- Deep dives: strings and constants, imports and exports, procedures, managed type graphs, native API usage.

## 4. Practical notes

- Prefer scoped queries (one string pattern, one procedure) over whole-binary deep passes; some analyses take minutes. If the server is configured with a short request timeout, budget accordingly.
- Large results are truncated to the session output limit with spill to disk; narrow the query instead of paging through huge output.
- If a call fails with `capability_unavailable`, read the message: it usually lists the exact candidate provider ids or the remediation to apply.
- rea reads files only; it never executes the target.
