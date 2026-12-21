---
name: deslop
description: "Remove AI-generated code slop from a diff and match the style of the surrounding code. Use before a review or commit, or when the user says the code looks AI-written, over-commented or over-defensive."
metadata:
  stage: build
---

# Deslop

Check the diff against main and remove AI-generated slop introduced in the branch.

## Focus Areas

- Extra comments that are unnecessary or inconsistent with local style
- Defensive checks or try/catch blocks that are abnormal for trusted code paths
- Casts to `any` used only to bypass type issues
- Deeply nested code that should be simplified with early returns
- Wrappers with one caller, options nobody sets, and dead code
- Other patterns inconsistent with the file and surrounding codebase

## Guardrails

- Keep behavior unchanged unless fixing a clear bug.
- Prefer minimal, focused edits over broad rewrites.
- Keep the final summary concise (1-3 sentences).
