---
name: using-figma
description: "When the user wants Figma work beyond one quick look: reading a design file's pages and frames, finding a component or frame, exporting frames as images, or leaving a comment on a design (goes through review), read this before your first Figma step. It cannot edit or create designs."
---

# Using Figma

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Figma through Figma REST API for reads, exports and comments. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Use ReadFigmaFile, ListFigmaFileItems and DownloadFigmaNode on exact Design file/node references. CreateFigmaComment prepares a comment through its review path. Native design editing and generation are not available until Atlas has approved MCP access; do not claim frames, slides or libraries were created.

Read references/workflows.md for the task procedure. Discover the exact operation schema before
calling it and select the requested account. Describe missing capabilities honestly; guidance
cannot add a tool, grant or plan feature. Only tools offered in this run may execute.

## Results and repair

Keep native IDs, source/account identity, timestamps and any next-page or job handles. Separate
complete, partial and empty results. Read back a changed target or retain an authoritative
receipt before claiming completion. An uncertain write requires reconciliation before retry.

Use the returned distinction between reconnect, missing permissions, unavailable feature,
rate limit and temporary failure. Reconnecting does not repair a missing vendor app scope or
resource share by itself. Existing review, Compose and routine-source rules remain authoritative.
