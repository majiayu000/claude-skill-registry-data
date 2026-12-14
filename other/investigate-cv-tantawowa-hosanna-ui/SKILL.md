---
name: investigate-cv
description: >-
  Investigate CollectionView issues using the CV diagnostic report from the browser extension.
  Call get_cv_diagnostic_report() to get the report, then run follow-up MCP tools and read
  source code to identify root causes. Use when the developer clicks "Ask Agent" in the extension
  after running Diagnose on a CV recording.
---

# Investigate CV Issues

**References** (read in this order):
1. `general-methodology.md` — **Start here.** General debugging flow for ANY bug: classify → baseline → reproduce → narrow → code → verify. Tool cheat sheet.
2. Scenarios (step-by-step runbooks per issue type):
   - `cv-scenarios.md` — 12 CV scenarios (row vanished, stale data, wrong position, etc.)
   - `rendering-scenarios.md` — 6 rendering scenarios (flicker, invisible view, animation, etc.)
   - `focus-scenarios.md` — 7 focus scenarios (stuck, wrong target, loops, indicator, etc.)
3. Internals (architecture reference for reading source code):
   - `cv-internals.md` — CollectionView: state machine, row types, cells, pooling, data source
   - `rendering-internals.md` — Render pipeline: setState → ViewManager → reconciliation → SG nodes → DOM
   - `focus-internals.md` — Focus system: resolution algorithm, FocusManager, groups, events, nextFocusMap

When the user pastes a CV diagnostic prompt (or says "investigate CV issues"), follow this workflow:

## Step 1: Get the diagnostic report

```
get_cv_diagnostic_report()
```

This returns the cached report from the debug proxy with:
- **issues**: Deduped diagnostic results with confidence (definite/likely/possible)
- **context.affectedRows**: Row details (index, label, type, item count, cell count)
- **context.keySnapshots**: Key moments in the recording
- **summary**: Issue counts by type and severity
- **replay.keys**: The exact key sequence from the recording (for replay)
- **replay.keySequence**: Per-key details with step number and whether that step had an issue
- **replay.issueSteps**: Steps where issues were detected
- **replay.affectedRowIndices**: Row indices involved in issues

If it returns "no report available", tell the user to click **Investigate** in the extension first.

## Step 2: Triage by confidence

Focus on **definite** issues first, then **likely**. Skip **possible** unless nothing else found.

## Step 3: Replay and investigate

The report contains the exact key sequence from the recording. Use it to reproduce the bug with live MCP tools.

### 3a. Navigate to the starting position
First ensure you're on the same screen/CV as the recording. Use `get_state()` to verify.

### 3b. Replay up to the issue step
Find the first issue step from `replay.issueSteps`. Replay keys up to that point with instrumentation:

```
# Example: issue at step 7, keys are ["Down","Down","Down","Down","Down","Down","Right"]
# Replay first 6 keys to reach the state before the issue:
drive({ keys: replay.keys.slice(0, 6), delay_ms: 500 })

# Then replay the issue key with full instrumentation:
diff_state({
  keys: [replay.keys[6]],  // "Right" — the key that triggers the bug
  timeline: true,
  watch_cv_rows: replay.affectedRowIndices,
  watch_cells: true
})
```

### 3c. Capture screenshots at issue points
```
take_web_screenshot({ outputPath: "/tmp/cv-issue-step-7.png" })
```

### 3d. Run issue-specific tools

For each issue type, use the matching tool from `cv-scenarios.md`:

| Issue Type | Replay Tool |
|------------|------------|
| `row-vanished` | `trace_cv_rows({ keys: [issueKey], row_indices: affectedRowIndices })` |
| `unexpected-row-exit` | `diff_state({ keys: [issueKey], watch_cv_rows: affectedRowIndices })` |
| `cell-count-dropped` | `get_collection_view_slice({ row_index, scope: "row" })` |
| `focus-jumped` | `diff_state({ keys: [issueKey], timeline: true })` |
| `scroll-jumped` | `diff_state({ keys: [issueKey], animation_frames: true })` |

### 3e. Compare live data against recording
The report's `context.keySnapshots` shows what the recording captured at key moments. Compare against what the live tools show — differences reveal what changed.

## Step 4: Read source code

Based on what Step 3 revealed, read the relevant source. See `cv-scenarios.md`, `rendering-scenarios.md`, or `focus-scenarios.md` for per-issue file paths. Quick reference:

| Area | Key Files |
|------|-----------|
| CV state/animation | `src/hosanna-list/CollectionView.ts` |
| Row types | `HorizontalRow.ts`, `GridRow.ts`, `CustomViewRow.ts` |
| Cell recycling | `BaseCell.ts`, `DynamicCell.ts` |
| Layout | `BaseCollectionViewLayout.ts` |
| Focus | `CollectionViewFocusManager.ts` |
| Data source | `CollectionViewDataSource.ts` |
| Fragments | `src/hosanna-ui/views/lib/ViewFragmentProvider.ts` |

## Step 5: Fix and verify

1. Make the code fix
2. Wait for rebuild (web: automatic with vite, Roku: `deploy_roku()`)
3. Replay the SAME key sequence:
```
drive({ keys: replay.keys, delay_ms: 500 })
```
4. Run the same investigation tools from Step 3 — the issue should be gone
5. Take a screenshot to confirm:
```
take_web_screenshot({ outputPath: "/tmp/cv-after-fix.png" })
```

## Step 6: Report findings

For each issue, report:
1. **What's wrong** (from diagnostics + replay)
2. **Why** (from live MCP tool investigation + source code)
3. **The fix** (specific code change made)
4. **Verification** (replay confirmed issue is gone)

Keep it concise — the developer already knows the symptoms from the extension.
