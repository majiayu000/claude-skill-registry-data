---
name: d4-rag-work
description: "Execute a d4-rag-plan (or a small bounded task): impact before every symbol edit, plan tests, detect_changes before every commit."
---

# d4-rag-work — execute a plan

Execute a plan from `d4-rag-plan` as verified steps. This skill **does** edit code.

```
/d4-rag-work docs/plans/<plan>.md
/d4-rag-work                    # newest docs/plans/*d4-rag-plan*.md
/d4-rag-work <small task>       # direct mode (1–2 files only)
```

Follow `AGENTS.md`. Prefer MCP `user-d4-ai-rag` / `d4-ai-rag`.

## Input triage

- **Plan path** (or newest `docs/plans/*d4-rag-plan*.md`): normal mode.
- **Bare task**: only if 1–2 files and no architectural decisions; otherwise recommend `d4-rag-plan`.

## Phase 1 — Load and re-anchor

1. Read the plan; parse §11 `implementation_context`.
2. Note HEAD and dirty state. If the tree drifted materially from the plan’s
   evidence note, re-check key symbols with `context` / `impact` before editing.
3. Skip steps already landed; do not re-execute completed §6/§7 items blindly.

## Phase 2 — Execute

For each implementation step:

1. **Before editing a named symbol:** `impact({target, direction: "upstream"})`.
   Warn and pause on HIGH/CRITICAL.
2. Make the minimal change; honor `avoid`.
3. Run tests / verification commands from the plan when behavior changes.
4. **Before every commit:** `detect_changes({scope: "unstaged"})` (and
   `compare` vs the repo default branch from AGENTS.md when finishing).
   Confirm changed symbols match the intended scope.

## Phase 3 — Finish

- Summarize commits, deviations from the plan, and remaining open questions.
- If structural drift blocks progress, stop and recommend `d4-rag-plan` Deepen
  (do not invent a new architecture mid-flight).
- Optionally refresh the index: `d4-ai-rag-intel analyze` when many symbols moved.

## Direct mode

Same discipline without a plan file: impact → edit → verify → `detect_changes`
before commit. Refuse large scopes.
