---
description: Preview and run a scoped editor-only Python batch in Unreal Editor for asset audits, imports, naming or repetitive content work. Use an existing MCP tool first when it covers the operation. Keep runtime gameplay in C++.
argument-hint: "<editor task> [content folder] [preview or apply]"
---

# Run an editor batch

Requested task — `$ARGUMENTS`

For material inspection, including graph connections, instance overrides or unsaved previews, follow `${ECU_ROOT}/skills/unreal-standards/references/materials.md`. Reuse the guide if already loaded. Use supplied evidence only and stop before editor discovery, batch preview or Python. If the guide is unavailable, explain the gap and stop. For material-only questions, skip other guides and answer here.

For PCG graph diagnosis, use `${ECU_ROOT}/skills/unreal-standards/references/pcg.md` with supplied evidence only. Stop before discovery or Python batch preview. If unavailable, report the gap and stop.

For imports, follow **Import verification** in the Python guide below. Keep the source files, destination packages and unchanged neighbors in the comparison.

Start in **preview**. A request to build an ECU skill or to explain a workflow does not authorize acting on a project.

During previews and diagnosis, never switch maps, reload the current map, create a level or save. Read `${ECU_ROOT}/skills/unreal-standards/references/python.md` and `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`. When reporting unsaved map edits (including external packages) or reviewing a requested level switch, reload or creation, follow **Level transitions** in the Python guide. Apply the same checks before acting. If the guide or protection is unavailable, stop. Do not use the batch fallback below.

1. Identify the requested result, content root and selected assets. For gameplay or packaged execution, stop the Python path and plan C++ instead. Prefer an existing focused MCP tool. Use `/ecu:add-commandlet` for a repeatable headless task.
2. Inspect the actual editor capabilities. If Python or the required tool is unavailable, report the missing prerequisite and offer the native editor route or a reviewed script for later. Never enable a plugin, restart the editor or install packages implicitly.
3. Build a read-only inventory using asset metadata. Normalize package paths, verify folder boundaries and exclude everything outside the agreed scope. Present a stable table of original path, proposed result, reason and conflict. Include counts and a sample for large batches. A report-only task ends here.
4. Before applying, show which operations support undo, which need a backup and which packages would be saved. Obtain approval for the exact changes and any saves. Recheck every selected row before the first write. If a source, destination or dependency changed since preview, stop and refresh the plan. An occupied destination with matching values alone cannot establish a completed save.
5. Execute only the approved, conflict-free rows in bounded batches on the editor thread. Check each result. On cancellation or partial failure stop further writes, preserve the successful list and report remaining work. Never retry the full batch blindly.
6. Query the editor again. Compare actual results with the plan, check references, report dirty packages and repeat the preview. Previously completed changes should disappear. List unresolved conflicts, failed items and recovery steps. Never claim an edit based on script output alone.

Example — `/ecu:editor-script preview Static Mesh names under /Game/Props`. The first response is a proposed rename table and has zero writes.
