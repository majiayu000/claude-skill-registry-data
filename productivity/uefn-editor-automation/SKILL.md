---
name: uefn-editor-automation
description: Maps an installed Python automation package for UEFN to safe game-making tasks — level health, procedural arenas, asset organization, a Verse bridge and documented editor quirks — while keeping Epic's official MCP first. Use when a project already has Python editor tooling installed and the owner asks what it can do.
---

# UEFN Python editor automation

## Result

A checked decision about whether installed automation should do a job: which capability fits, what the tool will touch, which official MCP tool would be safer, and how the result will be read back. The skill never treats a tool name as proof that the call works in the current UEFN version.

## When to use

- The island project already contains an installed Python automation package for UEFN.
- A bulk editor task is needed: many device property edits, asset organization, arena blockout or level health checks.
- The owner asks what the installed automation can do compared with the kit's MCP skills.

**When not to use:** a project without the automation installed, a task already covered by `mcp-tool-contracts`, or any write that would bypass the lab guard. Do not use external automation to avoid an MCP refusal.

## Workflow

1. Prefer the official Epic MCP path first. Use installed automation only when it offers a real capability the MCP does not, or when the project already relies on it.
2. Confirm the project version and the installed package version. Quirks are version-bound; a recipe from another release is not evidence.
3. Name the exact tool and the resources it will touch: actors, assets, content folders, Verse files or an MCP bridge.
4. Read the tool's manifest or registry entry before calling it. Check required arguments and expected return shape.
5. For bulk writes, run on a copy or in the lab project first and record a snapshot of the affected actors or assets.
6. Treat every tool result as data: check success, changed paths and skipped items before continuing.
7. For Verse-related tools, still build with the official build path. A generated snippet is not a compiled script.
8. For an MCP bridge, keep it loopback-only, use the current secret and never place credentials in island files or docs.
9. Read back in the editor: open the level, inspect the device or asset, and check the Verse build log where relevant.
10. Clean up probes and archive the command list with the verdict; do not record source credits or provenance in project docs.

## Errors (symptom, cause, remedy)

- **Tool not found after update:** registry or version changed. Re-read the manifest instead of guessing the name.
- **Init script did not register tools:** editor version suppressed the auto-loader. Register explicitly or use the supported path; do not patch engine files.
- **Bulk edit hit wrong devices:** selection or filter was too broad. Restore the snapshot and narrow the scope.
- **Verse snippet does not compile:** generator output was treated as final. Build, read errors and fix through `uefn-verse-build`.
- **Bridge refuses a connection:** secret or loopback settings changed. Reconfigure from the supported client; never expose the bridge.
- **Older docs describe a removed command:** version-specific knowledge went stale. Trust the installed registry and current manifest.

## See also

`mcp-tool-contracts`, `uefn-mcp-lab-guard`, `uefn-level-devices`, `uefn-verse-build`, `uefn-assets-data`, `uefn-version-upgrade`
