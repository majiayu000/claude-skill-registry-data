---
name: asset-audit
description: Audits a UEFN project's asset inventory for naming drift, duplicate or orphaned content, missing references, wrong folders and broken dependencies. Use before a publish, after a bulk import or when the content browser no longer reflects the plan.
---

# Project asset audit

## Result

A numbered cleanup list with exact asset paths, the rule each item breaks, the risk level and whether it is safe to delete, rename or rewire. The audit changes nothing by itself; it gives the owner a reviewable plan.

## When to use

- A bulk import, tool script or generator may have left duplicates or stray objects.
- Names no longer follow the `custom_*` and prefix conventions of the project.
- An asset is missing in a build but appears to exist in the content browser.
- Before a private publish when the project has grown quickly.

**When not to use:** measuring triangles or texture size of one mesh (use `asset-optimization`), creating or editing a material (use `uefn-materials`), or renaming Verse-referenced devices blindly (use `uefn-level-devices` and ask for a rename plan).

## Workflow

1. Define the naming convention for the project: content folders, type prefixes and allowed exceptions. Do not invent it during the audit.
2. Build the inventory from the content browser or asset registry, not from the file explorer alone.
3. Group findings by rule: name, folder, duplicate, orphan, missing reference, oversized or unreferenced variant.
4. For each finding, name the last user or system that may depend on it. A Verse reference or event binding blocks a rename.
5. Check references with the editor tool; do not infer dependency from similar names.
6. Rank by risk: build-breaking first, then confusing, then cosmetic. Keep the list short enough to action.
7. Propose one action per item: delete, rename with a reference plan, move to an archive folder or leave with a reason.
8. Apply changes in small batches and re-run the inventory after each batch.
9. Read back a sample of affected assets and one play session before calling the audit done.
10. Record which rules were added to prevent the same drift.

## Errors (symptom, cause, remedy)

- **Audit is thousands of lines:** no grouping or risk rank. Group by rule and show blockers first.
- **Renaming broke Verse:** references were not inspected. Stop, list every reference and ask for a planned rename.
- **Orphan turned out to be used:** editor references were skipped. Re-check with the dependency tool before deletion.
- **Duplicates keep returning:** the import or generator step was not fixed. Change the source process, not only the assets.
- **Clean audit but broken build:** missing references were not part of the inventory. Add a reference check before publishing.

## See also

`asset-optimization`, `art-bible`, `uefn-assets-data`, `uefn-level-devices`, `uefn-private-publish`
