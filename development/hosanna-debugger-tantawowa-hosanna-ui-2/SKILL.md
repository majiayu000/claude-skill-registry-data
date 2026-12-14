---
name: hosanna-debugger
description: >-
  Debug and drive Hosanna UI apps via the hosanna-debugger MCP (focus, keys, view hierarchy,
  CollectionView, Roku logs/screenshots). Use for runtime inspection, navigation tests, and
  device debugging—not for writing framework code.
---

# Hosanna Debugger MCP Skill

Use this skill to **debug, inspect, and remotely drive** Hosanna UI applications (web or Roku) through the **hosanna-debugger** MCP server.

---

## RULE #0: Observe with MCP tools FIRST — fall back to code only if MCP fails

When the user asks to **see**, **show**, **observe**, **inspect**, or **check** what happens in the UI:

1. **First**: Try the MCP tool (see table below). This is instant and shows actual runtime state.
2. **If MCP fails** (app not connected, tool error): Tell the user, then fall back to reading source code.
3. **Never** add console.log or modify code just to observe — ask the user first if MCP isn't available.

| User says (plain English) | You call (MCP tool) |
|---|---|
| "Show me what happens when I press Left" | `diff_state({ keys: ["Left"] })` |
| "What changes when the menu gets focus?" | `diff_state({ keys: ["Left"], watch_hids: ["<tabController_hid>"] })` |
| "Give me timeline for Down 3 times" / "timeline when pressing X N times" | `diff_state({ keys: ["Down","Down","Down"], timeline: true })` |
| "diff_state in table format" / "table output" / "show as table" | `diff_state({ keys: [...], format: "table" })` |
| "timeline + JSON" / "markdown and JSON" / "both formats" | `diff_state({ keys: [...], timeline: true, format: "both" })` — **one run**, keys sent once |
| "timeline in table format for Down 3 times" | `diff_state({ keys: ["Down","Down","Down"], timeline: true, format: "table" })` |
| "Run diff_state" / "diff state" / "state diff" | `diff_state({ keys: [...], timeline: true, format: "table" })` — ALWAYS call the MCP tool |
| "Is anything broken?" / "Health check" | `diagnose()` |
| "Is the CollectionView healthy?" / "Run CV diagnostics" | `diff_state({ keys: ["Down"], diagnose_cv: true })` — 6 automated checks: focus-in-window, row-position-audit, gap-detection, empty-row, animation-stuck, stale-position |
| "What's the scroll position?" / "Show me virtualY" | `diff_state({ keys: [...], format: "both" })` → `cv_state` in JSON: `virtualY`, `targetVirtualY`, `firstVisibleRow`, `lastVisibleRow`, `viewportHeight` |
| "How many cells are rendered?" / "Are rows empty?" | `diff_state({ keys: ["Down"], diagnose_cv: true })` → per-row `cells N/M rendered` in output |
| "Show me the animation curve" / "Raw frame positions" | `diff_state({ keys: [...], per_key_animation: true })` → `frames[]` per key with row Y + cell Y at each timestamp |
| "Is the scroll overshooting?" / "Why does Up feel different?" | `diff_state({ keys: [...], per_key_animation: true })` → enhanced verdicts: `smooth`, `jump`, `overshoot`, `stall`, `jank` |
| "What's focused right now?" | `get_state()` → check `focus` field (default: table format) |
| "Where am I?" / "What screen is this?" | `get_state()` (table format) or `get_state({ format: "markdown" })` |
| "What does view X look like?" | `get_view_details({ _hid: "X", isFullObject: true })` |
| "What changed this property?" / "Who set visible to true?" | `get_view_details({ _hid: "X", include_history: true })` |
| "Is the animation smooth?" / "Why does it jump?" | `diff_state({ keys: [...], animation_frames: true })` — frame capture during animation |
| "Which key caused the jump?" / "Per-key animation" | `diff_state({ keys: [...], per_key_animation: true })` — verdict for each key |
| "Timeline + animation frames" | `diff_state({ keys: [...], timeline: true, animation_frames: true })` — both work together |
| "Show handler chain" / "trace with table format" | `trace_handlers({ keys: [...], format: "table" })` |
| "Navigate to the details screen" | `navigate_to_target()` or `go_to()` |
| "Show me the focus structure" | `get_focus_graph()` |
| "Find the save button" | `find_views({ query: "save" })` |
| "Record this flow for regression" | `test({ action: "start", name: "..." })` then steps |
| "Are there any errors in the logs?" | `logs({ action: "errors" })` |
| "What's in my grid?" / "Show me the rows" | `get_collection_view()` (table format by default) or `get_collection_view({ show_cells: true })` for cells |
| "Which rows are virtualized?" / "Why is that row empty?" | `get_collection_view()` → compare rows with `cells: []` vs populated |
| "Track row recycling" / "Show virtualization state" | `diff_state({ keys: [...], timeline: true })` → look for `[RECYCLED]`, `[POOLED]` markers |
| "Debug CV without specifying rows" / "Auto-watch CV" | `diff_state({ keys: [...] })` → `auto_watch_cv: true` (default) auto-detects CV context |
| "Are any images or titles missing?" | `get_collection_view()` → check `cellTitle` and `dataMap` per cell |
| "What cell type does this row use?" | `get_collection_view()` → check `cacheKey` and `constructor` per row |
| "What changes when I scroll down/right?" | `diff_state({ keys: ["Down"] })` or `diff_state({ keys: ["Right"] })` |
| "Does the grid keep its position after back?" | `get_collection_view()` before and after push/pop → compare `focusedRowIndex` |
| "How many CollectionViews are on screen?" | `get_collection_view()` → count top-level entries in result |
| "Which CollectionView has focus?" | `get_state()` → compare `focus._hid` to each CV's `_hid` |
| "I moved focus but the wrong panel / tab / grid is still active" | See **Focus ≠ committed state** below → usually **`Select`** to commit, then `get_state()` / `get_app_structure()` to verify |
| "Cell data" / "first N cells" / "bindings for this cell" | See **CollectionView cell data (mandatory format)** below → `get_collection_view_slice` or `get_collection_view` |

**CRITICAL: When the user mentions `diff_state`, `timeline`, `table format`, or asks to "run" any debug command — you MUST call the MCP tool. NEVER say "I can't run MCP" if the tool is available.**

**Output formatting:**
- MCP table output contains ANSI color codes for terminal display
- When showing results, put them in a **code block** to preserve formatting
- If user says "raw output" / "don't strip colors" / "preserve formatting" → show the exact MCP response in a code block, no summarization
- If user says "full output" / "everything" → show complete tables and all steps, don't condense

### CRITICAL: `diff_state` — one key sequence per question (no duplicate runs for format)

Tools like **`diff_state`**, **`drive`**, and **`batch_commands`** that **send keys** **mutate the app**. Running the **same** key sequence **twice** (e.g. once with `format: "table"` and again with `format: "markdown"`) **scrolls / navigates twice** and invalidates the first result. **Never** do that.

| Need | Do this |
|------|--------|
| Human-readable **and** machine-readable from **one** `diff_state` | Use **`format: "both"`** (markdown summary + fenced structured JSON block). Implemented in **hosanna-tools** MCP `diff_state`. There is **no** raw-JSON-only `format`. |
| Default (omit `format`) | **`format: "table"`** — ANSI tables for terminal/log. |
| Only chat-friendly markdown | **`format: "markdown"`**. |
| Only terminal table (ANSI) | **`format: "table"`** (same as default). |

If you already ran `diff_state` and the user asks for a different **format** on the **same** keys: **do not re-send keys**. Prefer **`format: "both"`** on the **next** similar request, or **summarize / reformat** the structured payload you already have in the conversation.

**Re-running the same navigation for other reasons:** If you must repeat a test (e.g. user wants to verify again), **re-establish baseline UI** first: **`get_state()`**, then restore position using the app’s real flows (**`go_to`**, **`navigate_to_target`**, **`find_path_to`**, home/deeplink, or **reload** the web app). Do not assume **Up** × *n* equals exact inverse of **Down** × *n* unless you have confirmed it for that screen.

**Note:** **`timeline: true`** and **`watch_cv_rows` + `animation_frames: true`** (row animation frame capture) are **mutually exclusive** in the server: row frame sampling runs only when **`timeline` is false**. Use two intentional runs with different flags if you need both — and **reset UI** between them if the sequence must start from the same scroll position.

**If the app is connected (check with `health()`), ALWAYS prefer MCP observation over code reading.**

---

## CollectionView cell data (mandatory format and row rules)

Use this whenever the user asks for **cell data**, **data for cell(s)**, **first N cells**, **show bindings**, **what’s in this tile**, or similar — for **one cell or many**.

### Which row? (ask if ambiguous)

- **Focused row** — The user said **focused row**, **current row**, **the row I’m on**, **in this row**, **cells where my focus is**, or clearly means the row under the CV cursor **without** naming another row → take **`focusedRowIndex`** from **`get_state()`** → **`collectionViews[]`** entry whose **`_hid`** matches **`focus._hid`** (or the only CV if there is one). **Do not ask** which row; state in the answer: row index, **`rowLabel`**, and that it is the focused row.
- **Explicit row** — The user gives a **numeric row index** (0-based) or a **row label** (e.g. "Live TV", "New This Month") → resolve the row from **`get_collection_view`** (`row.index`, `rowLabel`) and use that **`row_index`**.
- **Ambiguous** — The user says **first N cells** / **first three tiles** / **cells 0–2** **without** saying *which row* and **without** saying *focused* → **ask one short question before fetching**:
  - Should the data be for **(A) the focused row** (current `focusedRowIndex`), **(B) a row index** (which number?), or **(C) a row by name** (which label)?

**Do not assume row 0** when the user might mean the focused row.

### Fetch (prefer one round-trip)

1. **`get_collection_view_slice`** (preferred when available):
   - `scope: "cells"`
   - `row_index`: resolved data-source row index (matches `row.index` in snapshots)
   - `cell_indices`: e.g. `[0, 1, 2]` for “first three cells”, or `[k]` for a single cell
   - `collection_view_hid`: **required** when multiple CollectionViews exist — use the CV **`_hid`** for the grid in question (usually the one matching **`focus._hid`** from `get_state()`).
2. If the slice tool is missing, use **`get_collection_view`** and read **`rows[row_index].cells[]`**.

### Mandatory answer layout (always; single cell or multiple)

**Do not** reply with only a blob of JSON unless the user explicitly asks for raw JSON.

For **each** cell, use this structure:

1. **Title**: `### Cell {cellIndex} — {primary title}`
   Use `cellTitle`, or `title` / first line from **`dataMapValues`**, or `item.title` when present.
2. **Context line** (once per answer block is enough if all cells share one row):
   From **`get_collection_view`** / slice: name the **row** — e.g. `Row {rowIndex}: "{rowLabel}"` — and state **`index / rowIndex`** for the cell. If the snapshot includes global CV focus, you may add `CollectionView focus: row {focusedRowIndex}, item {focusedItemIndex}` when it helps.
3. **Field | Value table** (required):

| Field | Value |
|-------|-------|
| index / rowIndex | e.g. `0 / 2` |
| _hid | … |
| cacheKey | … |
| cellSize | … |
| viewStatus | … |
| translation | … |
| cellTitle | … (if present) |
| cellContentId | … (if present) |

4. **Fragment child nodes** — From the cell’s fragment (`children`, or `viewsById` / `dataMapViewsById`): list **stable ids**, e.g. `poster, titleLabel, descriptionLabel, …` (badge labels if any).
5. **Resolved bindings** — Subsection **`Resolved bindings (dataMapValues)`**: for each bound view, the important fields (e.g. `poster.uri`, `titleLabel.text`) with **resolved values**; shorten long text with ellipsis in the table and note truncation.
6. **Item** — If the cell payload includes **`item`**, add **`Item (data)`** with a compact bullet or table of main fields (`contentId`, `title`, `imageUrl`, booleans like `showOnNowBadge`, genres, etc.).

Repeat sections **3–6** for each cell when multiple cells are requested.

---

## CRITICAL: Screen Verification & Navigation Tracking

**BEFORE doing ANY work, you MUST verify you're on the correct screen.**

### MANDATORY: Verify Current Screen First

```text
# ALWAYS start every action with this check:
get_state() → Check context.navigation.activeTabNavCurrentScreenId
             → Does it match your target screen ID?
             → If NO → Navigate first, don't waste tokens!
```

### MANDATORY: Record Your Navigation Path

When navigating to a screen, **record the exact steps** so you can replay after restart:

```text
# AUTOMATED: Use navigation session tools
start_navigation_session({ targetScreen: "AgenticDebuggingCVScreen" })
navigate_to_target({ button: "Agentic Debugging Rig", expectedScreen: "AgenticDebuggingCVScreen" })
stop_navigation_session()
# → Saves path for replay: replay_navigation({ targetScreen: "AgenticDebuggingCVScreen" })
```

```text
# MANUAL: Record steps if needed
NAVIGATION_PATH: Springboard → "Sample Apps" → Right → "Debug" → Select
                 → Right → "Agentic Debugging Rig" → Select → "openCVScreen" → Select
TARGET_SCREEN_ID: agenticDebuggingCVScreen
ROOT_NAV_DEPTH: 2
```

### Anti-Pattern: Starting Work Without Screen Verification

```text
# BAD - Wastes tokens on wrong screen
Agent: "Let me check CollectionView state..."
→ Empty result → Confusion → Eventually realizes: wrong screen!

# GOOD - Verify first
get_state() → Check activeTabNavCurrentScreenId
→ Wrong screen? Navigate first!
→ Correct screen? NOW start debugging
```

---

## When to use

**Use when the user wants to:** debug, test a flow, check focus, read logs, take screenshots, inspect views, send remote keys, run assertions, record/replay UI tests, or batch multiple debug commands.

**Do not use for:** authoring framework code, builds, or general TypeScript questions (use the main Hosanna UI / codebase context instead).

---

## Preferred: High-Level Tools (15 tools cover 95% of use cases)

| Tool | Purpose | Replaces |
|------|---------|----------|
| **`health`** | Quick health check - verify debugger is working (USE FIRST!) | Manual connectivity check |
| **`get_state`** | Get focus + context + CV in ONE call; `format: "table"` (default), `"markdown"`, or `"json"` | Replaces separate GetFocusedView + GetDebugContext + GetCollectionView commands |
| **`get_app_structure`** | Get app's navigation structure (sections, buttons, tabs) | Reading code to find navigation targets |
| **`navigate_to_target`** | Auto-navigate to section/button/tab/viewClass; **NEW: `expectedScreen` param** | Manual key calculation + `drive()` |
| **`find_path_to`** | Calculate key sequence without navigating (planning) | Manual path calculation |
| **`go_to`** | Navigate to target by label/id, auto-calculates keys | Manual key math + `send_key_sequence` |
| **`drive`** | Send keys with before/after capture; **NEW: records steps when session active** | `send_key` + `get_state` |
| **`check`** | Run assertions (focus, visible, screen, cv_position, property) | Manual inspection + comparison |
| **`test`** | Recording control with auto log capture per step | Multiple recording tools |
| **`logs`** | Get/search/clear/analyze console logs | `get_roku_logs` + `search_roku_logs` |
| **`diff_state`** | Compare view state before/after keys; `timeline: true` for per-key; `animation_frames: true` for animation debugging; `window_size` for row windowing; `auto_watch_cv` (default: true) auto-detects CV context; **Changes Summary at top** | Manual before/after comparison |
| **`diagnose`** | Auto-detect common issues (empty cells, data binding, view stuck, errors) | Manual pattern hunting |
| **`get_focus_graph`** | Get runtime focus graph for generic navigation planning | Reading code to understand layout |
| **`find_views`** | Search focus graph for views by text/id/type | `find_and_navigate` for discovery only |
| **`plan_key_path`** | BFS planner: shortest key path from focus to target | Manual key path calculation |

### Navigation Safety Tools (NEW - Prevent Wasted Tokens!)

| Tool | Purpose | When to Use |
|------|---------|-------------|
| **`verify_on_screen`** | Verify app is on expected screen | **ALWAYS FIRST** before debugging work |
| **`start_navigation_session`** | Start recording navigation path to target | Before navigating to new screen |
| **`stop_navigation_session`** | Stop recording, get replay keys | After successful navigation |
| **`get_navigation_status`** | Check current screen and session info | When unsure of current state |
| **`replay_navigation`** | Replay saved path after app restart | After app restart to return to screen |

**Why these matter:** Agent training showed 80%→100% success rate when using screen verification!

### Config Bug Detection Tools (NEW - Agents Miss 50%+ of Config Bugs!)

| Tool | Purpose | When to Use |
|------|---------|-------------|
| **`scan_config`** | Scan app.config.json for height:0, isVariableWidth, missing refs | After navigating to target screen |
| **`check_data_bindings`** | Compare ${data.X} bindings against actual runtime data | When cell text is empty/wrong |
| **`get_bug_checklist`** | Get checklist of bug categories for a screen | Starting debug on test rigs |

**Common config bugs auto-detected:**
- `height: 0` in rows.* (breaks row rendering)
- `isVariableWidth: true` without callback (cells don't resize)
- `${data.name}` when data has `title` field (empty text)
- Missing `cellSettingsKey` references

```text
# After navigating to target screen:
scan_config({ configPath: "/path/to/app.config.json" })
→ { "issues": [{ "type": "height_zero", "location": "rows.X" }] }

check_data_bindings({ configPath: "/path/to/app.config.json", cellSettingsKey: "cells.myScreen" })
→ { "mismatches": [{ "binding": "name", "suggestion": "Did you mean 'title'?" }] }

get_bug_checklist({ screenName: "AgenticDebuggingCVScreen" })
→ { "totalBugs": 17, "checklist": { "typescript": 14, "config": 3 } }
```

### Navigation Discovery Tools (NEW)

**Use these to navigate without reading code:**

```text
# 1. Discover what's available
get_app_structure()
→ {
    "appType": "springboard",
    "springboard": {
      "sections": [
        { "index": 0, "title": "Sample Apps", "buttons": [...] },
        { "index": 1, "title": "Debug", "buttons": [
          { "index": 0, "label": "Agentic Debugging Rig", "viewClass": "AgenticDebuggingRig" }
        ]}
      ]
    }
  }

# 2. Navigate to target automatically
navigate_to_target({ button: "Agentic Debugging Rig" })
→ { "success": true, "keys_sent": ["Down", "Right", "Select"] }

# 3. Or just plan the path (dry run)
find_path_to({ viewClass: "AgenticDebuggingCVScreen" })
→ {
    "found": true,
    "path": ["Down", "Right", "Select"],
    "steps": [
      { "action": "Navigate to Debug section", "keys": ["Down"] },
      { "action": "Enter button area", "keys": ["Right"] },
      { "action": "Open AgenticDebuggingRig", "keys": ["Select"] }
    ]
  }
```

**When to use which:**
- `get_app_structure()` → First time in app, need to discover what exists
- `navigate_to_target()` → Know where you want to go, auto-navigate
- `find_path_to()` → Planning, need to understand path before executing

### Focus ≠ committed state (universal — not only springboard)

Across Hosanna apps, **keyboard focus** and **what content or mode is actually active** are often **different**:

- **Directional keys** move focus (highlight) between focusable views.
- **Select** (or the control’s **activate** behavior) often **commits** that choice: switching tabs, loading a panel, applying the focused filter, opening the master row’s detail column, etc.

This shows up **everywhere**, not just the springboard: **TabSelector** and **side menus** (focus on “Movies” vs Movies content visible), **filter rows**, **master–detail** layouts, **two-column** springboards (section list vs rig grid), and any screen where the user must **confirm** a row before the main area updates.

**Typical agent mistake:** Moving focus onto the right **label** or **section** but **not** pressing **Select**, so automation still drives keys against the **previous** tab, grid, or content region. `navigate_to_target` may then compute a path against the wrong active region.

**Required workflow (any screen):**

1. Use **`get_state()`**, **`get_debug_context()`**, **`get_app_structure()`** (when available), and/or **`get_focus_graph()`** to learn both **where focus is** and **what is actually selected / visible** (active tab, active section, stack depth, route).
2. If those **disagree** with your goal (e.g. focus on “Sample Apps” but content is still another section): move focus if needed, then press **`Select`** to **commit** the focused item **before** further navigation or **`navigate_to_target`**.
3. Re-check the same signals until **committed state matches** the target, then continue.

**Springboard-specific fields** (when `appType` is `springboard` — concrete instance of the pattern):

| Field in `get_app_structure()` | Meaning |
|--------------------------------|---------|
| `springboard.selectedSectionIndex` | Which section’s **rigs are loaded/shown** in the grid (what the next grid **Select** applies to). |
| `currentFocus.sectionIndex` | Where **focus** is in the section menu (when `currentFocus.focusZone` is `sectionMenu`). |
| `currentFocus.focusZone` | `sectionMenu` vs rig grid — different key behavior. |

**Example:** Focus can sit on “Sample Apps” while `selectedSectionIndex` still points at another section — press **Select** on the section, confirm **`selectedSectionIndex`**, then open the target rig (e.g. “Hosanna Channel”).

### Focus Graph Tools (Generic Navigation - works on ANY screen)

These tools use a runtime **focus graph** — a complete map of every mounted view with layout type, directional overrides, and focus relationships. Unlike `navigate_to_target` (which is optimized for springboard/TabController), focus graph tools work on **any screen type**.

| Tool | Purpose | When to Use |
|------|---------|-------------|
| **`get_focus_graph`** | Get full focus graph (all views, layout types, focusable children) | Understanding unfamiliar screen layouts |
| **`find_views`** | Search focus graph for views by text, id, or type | Finding navigation targets on any screen |
| **`plan_key_path`** | BFS planner: compute key sequence from current focus to target | Planning navigation on non-springboard screens |

```text
# 1. Find what's on screen
find_views({ query: "Animation" })
→ { "matches": [{ "_hid": "h42", "id": "animBtn", "text": "Animation", "layoutType": "generic" }] }

# 2. Plan how to reach it (dry run)
plan_key_path({ targetText: "Animation" })
→ { "found": true, "keys": ["Down", "Down", "Right"], "visitedCount": 12 }

# 3. Or let navigate_to_target use the planner automatically as fallback
navigate_to_target({ target: "Animation" })
→ Uses focus graph BFS when app type is not springboard/tabController
```

**How the BFS planner works:**
- Simulates Hosanna's focus resolution: HGroup→Left/Right, VGroup→Up/Down, GridGroup→row-major
- Honors `nextFocusMap` overrides
- Bubbles up to parent when direction exits a container
- Returns shortest key sequence (BFS guarantees optimal path)

**When to use focus graph vs structured navigation:**
- `get_app_structure` + `navigate_to_target` → Springboard/TabController (fastest, most reliable)
- `get_focus_graph` + `plan_key_path` → Detail screens, custom layouts, any screen type
- `navigate_to_target` automatically falls back to focus graph when app type is `custom` or `navController`

### Debugging Navigation Failures

**Focus vs committed state first:** If `navigate_to_target` sent keys but the wrong content opened or verification failed, check **Focus ≠ committed state** above — focus may have moved without **Select** committing the tab, section, or list row that gates the next region.

When `navigate_to_target` reports success but the screen didn't open:

**Step 1: Verify with get_state()**
```text
get_state() → Check rootNavStackDepth
  - If unchanged → Navigation failed, screen didn't open
  - If increased → Navigation succeeded
```

**Step 2: Understand the view's focus zones**

Many views have **multiple focus zones** (e.g., side menu + content area). Read the view's `getViews()` to understand:
- What focusable groups exist
- How focus moves between them (which keys change zones)
- Which zone has the button that opens screens

**Step 3: Try directional keys before Select**

If Select doesn't work, focus may be in the wrong zone:
```text
send_keys_and_wait({ keys: ["Right", "Select"] })  # or Left, Up, Down
```

**Step 4: Read the target view's code**
```text
Glob: **/TargetView.ts
Read: getViews() → Understand layout and focus areas
```

**General pattern:** MCP tools calculate paths but may miss zone transitions. Always verify with `get_state()` and use the hybrid approach (MCP + code reading) to understand complex navigation models.

### Root initial focus vs what MCP shows (automated debugging)

Screens extend `BaseView`: **default root drill-down** uses `getInitialFocusId()`, which falls back to **`children[0].id`** when `initialFocusId` is unset. The first child is often a **full-screen background `Rectangle`** — focus may land there (or resolution may look “stuck”) even though the UI you care about is a tab bar or `TabSelector` **later** in the tree.

**When debugging focus with MCP:**

1. If **`get_state().focus` / `get_view_details`** shows an unexpected `name`, `_hid`, or **`state.text`** for the screen you just pushed, **read the screen’s `getInitialFocusId()` override** (or confirm it has none and thus uses first child). See `.cursor/rules/focus-navigation.mdc` — *Root / screen initial focus*.
2. Do **not** assume the visually obvious control is focused until verified.
3. **Fix is app-side:** override `getInitialFocusId()` on the **screen** to return the id of the real first control (e.g. `'episodeTabSelector'`), matching patterns like **`HosannaChannelDetailsScreen`** (`trailerBtn`). Optional: `canReceiveFocus(false)` on decorative rects — still override when the default id would be wrong.

**Relationship to `.isInitialFocus()`:** flags on inner groups only affect drill-down **into that group**, not the screen’s first focus step unless the screen’s `getInitialFocusId()` points at that subtree.

**Debugging with logs:**
```text
# Navigate and capture errors in one call:
drive({ keys: ["Select"], capture_logs: true })

# Analyze all recent errors after a flow:
logs({ action: "analyze" })
```

**Debugging visual issues (shifts, scrolls, animations):**
```text
# User says: "screen shifts right when pressing Right"
# Use diff_state to see exactly what changed:
diff_state({ keys: ["Right"], watch_hids: ["506"] })

# Returns:
{
  "diff": {
    "506": {
      "currentScrollPosition": { "before": [0,0], "after": [-162,0], "changed": true }
    }
  },
  "summary": "1 property change(s) detected"
}
# Diagnosis: ScrollView is scrolling horizontally → fix: set horizontalAlignment to None
```

**Debugging animation bugs (immediate jumps vs smooth transitions):**
```text
# User says: "menu collapse isn't animating, it just jumps"
# Use animation_frames to capture per-frame state during the transition:
diff_state({ keys: ["Right"], animation_frames: true, frame_interval_ms: 30 })

# SMOOTH animation (working correctly):
{
  "animation_capture": {
    "viewHid": "506",
    "frames": [
      { "frameIndex": 0, "timestamp_ms": 0, "isAnimating": true, "properties": { "translation.x": 184 } },
      { "frameIndex": 1, "timestamp_ms": 30, "isAnimating": true, "properties": { "translation.x": 125 } },
      { "frameIndex": 2, "timestamp_ms": 60, "isAnimating": true, "properties": { "translation.x": 66 } },
      { "frameIndex": 3, "timestamp_ms": 90, "isAnimating": false, "properties": { "translation.x": 0 } }
    ],
    "isSmoothAnimation": true,
    "isImmediateJump": false
  }
}

# BUG - Immediate jump (no animation):
{
  "animation_capture": {
    "frames": [
      { "frameIndex": 0, "timestamp_ms": 0, "isAnimating": false, "properties": { "translation.x": 184 }, "notes": "No animation!" },
      { "frameIndex": 1, "timestamp_ms": 30, "isAnimating": false, "properties": { "translation.x": 0 }, "notes": "IMMEDIATE JUMP" }
    ],
    "isSmoothAnimation": false,
    "isImmediateJump": true
  }
}
# Diagnosis: Animation not triggering → check animationStarted flag, transition callbacks
```

## Animation Capture Mode Selection

**Choose based on your goal:**

| Goal | Use This | What You Get |
|------|----------|--------------|
| **Per-key state snapshots** | `timeline: true` | State AFTER each key settles |
| **Frame-level animation detail** | `animation_frames: true` | Rapid frames DURING animation (16ms intervals, 60fps) |
| **Per-key smooth/jump verdict** | `per_key_animation: true` | Animation verdict for EACH key |
| **Both timeline + animation frames** | `timeline: true, animation_frames: true` | Per-key state + frame capture for LAST key ✓ RECOMMENDED |
| **Just before/after** | Neither (default) | Fastest, lowest overhead |

**Recommended combinations:**
- ✓ `timeline + animation_frames` — Per-key state snapshots + final animation detail
- ✓ `per_key_animation` alone — Per-key verdicts (smooth/jump) without full state
- ✓ `timeline` alone — State snapshots only, no animation detail

**Avoid (redundant/heavy):**
- ⚠️ `per_key_animation + animation_frames` — Redundant, per_key already gives verdicts
- ⚠️ `timeline + per_key_animation` — Use one or the other
- ⚠️ All three together — Overkill, use `timeline + animation_frames`

**Warning messages appear in output** when conflicting modes are used together.

**Limits (to prevent hanging):**
| Mode | Max Keys |
|------|----------|
| `timeline: true` | 15 |
| `per_key_animation: true` | 12 |
| Normal (neither) | 20 |

---

**Animation frame capture parameters:**
| Parameter | Default | Purpose |
|-----------|---------|---------|
| `animation_frames` | `false` | Enable per-frame capture during animation |
| `frame_interval_ms` | `16` | Milliseconds between frame captures (60fps) |
| `animation_timeout_ms` | `500` | Max duration to capture before stopping |

**Animation verdict appears at TOP of output:**
When `animation_frames: true`, the verdict summary appears immediately after the diff header (not buried at bottom):
```text
Animation: ✓ SMOOTH collectionView (7 frames, 98ms)
```
or for bugs:
```text
Animation: ✗ JUMP sideMenu (immediate, no animation)
```

**Auto-detect CollectionView context (`auto_watch_cv`):**
| Parameter | Default | Purpose |
|-----------|---------|---------|
| `auto_watch_cv` | `true` | Auto-enable `watch_cv_rows` and `watch_cells` when focus is in a CollectionView |

When `auto_watch_cv: true` (default), diff_state automatically:
- Detects if focus is in a CollectionView
- Enables row tracking for ±2 rows around focused row
- Enables cell tracking for the focused row

This eliminates the need to manually specify `watch_cv_rows` for most CV debugging.

**Per-key animation verdicts (`per_key_animation`):**

For multi-key sequences where you need to find which specific key caused a jump:

```text
diff_state({
  keys: ["Down", "Down", "Down", "Down", "Down", "Up", "Up", "Up"],
  per_key_animation: true
})
```

| Parameter | Default | Purpose |
|-----------|---------|---------|
| `per_key_animation` | `false` | Capture animation verdict (smooth/jump) for EACH key in sequence |

Output shows per-key breakdown:
```text
┌─ Per-Key Animation ─────────────────────────────────────────────────────────┐
│ Summary: 7 smooth, 1 jump                                                   │
├──────┬────────────┬───────────┬────────┬─────────────────────────────────────┤
│ Step │ Key        │ Verdict   │ Frames │ Details                             │
│    1 │ Down       │ ✓ smooth  │      5 │ Smooth animation (3 changes)        │
│    3 │ Down       │ ✗ jump    │      4 │ Immediate jump (1 change detected)  │ ← bug here!
...
└──────┴────────────┴───────────┴────────┴─────────────────────────────────────┘
```

**When to use per_key_animation:**
- Multi-key sequences like "Down x5, Up x3, Down x3"
- Need to find WHICH key in a sequence caused a jump
- Slower than `animation_frames` but gives per-key breakdown

**Debugging CollectionView navigation (timeline with row windowing):**
```text
# For large CollectionViews (100+ rows), use focus-centered windowing:
diff_state({
  keys: ["Down", "Down", "Down"],
  timeline: true,
  format: "table",
  window_size: 5  # ±5 rows around focus (default), shows 11 rows max
})

# Table output shows truncation markers:
#   CV collectionView: row 50, cell 0 (200 total rows)
#   ... 45 rows above ...
#   [row table with rows 45-55]
#   ... 145 rows below ...

# Row visibility markers in timeline mode:
#   - → ON [RECYCLED]  = Row recycled from pool (appeared in tracked set)
#   ON → -  [POOLED]   = Row returned to pool (removed from tracked set)
#   off → ON [%.ON]    = Row scrolling into view
#   ON → off [%..]     = Row scrolling out of view

# For narrow debugging, use window_size: 2 (shows only ±2 rows)
```

**diff_state Quick Reference (ALWAYS call the MCP tool when user asks):**

| User says | Parameters to use |
|-----------|-------------------|
| "timeline" | `timeline: true` |
| "table format" / "table output" | `format: "table"` |
| "Down 3 times" / "press X N times" | `keys: ["Down", "Down", "Down"]` |
| "window size 5" / "show 5 rows" | `window_size: 5` |
| "animation" / "capture frames" / "is it animating" | `animation_frames: true` |
| "frame interval 50ms" | `frame_interval_ms: 50` |
| "don't auto-watch CV" / "manual watch only" | `auto_watch_cv: false` |
| "per-key animation" / "which key caused the jump" | `per_key_animation: true` |

Example: "Give me timeline for diff_state in table format, pressing down 3 times"
→ `diff_state({ keys: ["Down", "Down", "Down"], timeline: true, format: "table" })`

Example: "Check if the menu collapse is animating smoothly"
→ `diff_state({ keys: ["Right"], animation_frames: true, format: "table" })`

**Use low-level tools only when** high-level tools don't cover your need.

**When something is wrong but you don't know what:**
```text
diagnose()
→ Returns:
{
  "issues_found": 2,
  "issues": [
    {
      "severity": "error",
      "type": "data_binding_mismatch",
      "location": "Cell 0 in row 0, view 'titleLabel'",
      "message": "Label has empty text but item has data: id, title, imageUrl",
      "suggested_fix": "Cell config may use wrong field name. Item has: id, title, imageUrl"
    },
    {
      "severity": "warning",
      "type": "inconsistent_settings_key",
      "location": "CollectionView cv, row(s) 2",
      "message": "Row(s) use different settingsKey 'rows.alt' while most rows use 'rows.main'"
    }
  ],
  "healthy": ["view_lifecycle", "no_render_errors"]
}
```
Use `diagnose()` FIRST when debugging unfamiliar issues - it auto-detects common patterns.

---

## MANDATORY: Hybrid Debugging Workflow (Read Code + MCP)

**Before using ANY MCP tools, you MUST understand the codebase context.**

The hybrid approach combines code reading with runtime observation:

### Step 1: Read Code FIRST

Before any MCP calls, search and read relevant source files to understand:

1. **Screen structure** - What components exist, their IDs, hierarchy
2. **Navigation paths** - Which button/tab leads where, nextFocusMap entries
3. **Component relationships** - Screen → CollectionView → rows → cells
4. **State management** - What @state fields exist, how they're used
5. **Data flow** - Where data comes from, how it's bound to views

```text
# Example: Debugging AgenticDebuggingCVScreen
1. Glob for: **/AgenticDebuggingCVScreen.ts
2. Read the file to understand:
   - Side menu buttons: backBtn, toggleMenuBtn, homeBtn, searchBtn, etc.
   - CollectionView: id='collectionView', uses BuggyCollectionView
   - nextFocusMap: Left→backBtn, Right→sideMenu (BUG!)
   - Data operations: addNewRow(), removeLastRow(), updateFirstItem()
```

### Step 2: THEN Use MCP

With code understanding, MCP calls are purposeful:

```text
1. health()      → Verify connection (ALWAYS FIRST)
2. get_state()   → Confirm current position matches code understanding
3. drive()       → Navigate with knowledge from code
4. diff_state()  → Observe runtime behavior, compare to expected
```

### Step 3: Correlate & Fix

1. **Compare observed vs expected** - MCP shows WHAT, code shows WHY
2. **Identify root cause in code** - Line number, exact snippet
3. **Fix and verify with MCP** - Complete the loop

### Why This Matters

| Approach | Problem |
|----------|---------|
| MCP-only | Blind navigation, wasted calls, can't understand WHY bugs exist |
| Code-only | Assumptions without verification, may miss runtime-only issues |
| **Hybrid** | Purposeful debugging, understands structure AND behavior |

**Example of hybrid debugging:**

```text
# 1. READ CODE: Found nextFocusMap with [Key.Right]: 'sideMenu'
#    This looks wrong - Right should stay in CV, not exit to menu

# 2. USE MCP: Verify the bug exists
drive({ keys: ["Right"] })
→ focus_changed: true, after.focus_id: "sideMenu"  # Confirmed!

# 3. FIX: Remove the erroneous [Key.Right]: 'sideMenu' entry

# 4. VERIFY with MCP:
drive({ keys: ["Right"] })
→ focus_changed: true, after.cv_cell: 1  # Fixed - Right moves within CV
```

---

## Debugging Protocol (MUST FOLLOW)

When debugging a screen or finding bugs, you MUST follow this **phased methodology**. Each phase has **gates** that must be completed before proceeding.

---

### Tool Restrictions by Phase

| Phase | ALLOWED Tools | BLOCKED Tools |
|-------|---------------|---------------|
| **Phase 1: Observe** | MCP tools, Read test spec ONLY | Read `.ts` source files, Edit, Write |
| **Phase 2: Diagnose** | MCP tools, Read source code | Edit, Write |
| **Phase 3: Fix & Verify** | Edit, Write, MCP tools | - |

**CRITICAL:** Do NOT read source code during Phase 1. Complete ALL MCP observations first.

---

### PHASE 1: OBSERVE (No Code Reading)

**Goal:** Find all bugs through runtime observation only.

**Checklist (complete ALL before Phase 2):**
- [ ] `health()` - Verify MCP connected
- [ ] Read test spec from `remote-debugging/test-specs/`
- [ ] `get_state()` - Capture initial state
- [ ] `diagnose()` - Auto-detect obvious issues
- [ ] Navigate to target screen via `drive()`
- [ ] Execute EACH test case from spec with `drive()`
- [ ] Document findings in **Phase 1 Output Format** (below)

**Available test specs:**
| Screen | Spec File |
|--------|-----------|
| AgenticDebuggingCVScreen | `remote-debugging/test-specs/agentic-debugging-cv-screen.md` |

**Phase 1 Output Format (REQUIRED for each test case):**
```
### TC-XXX: [Test Case Name]

**Expected (from spec):** [What SHOULD happen]

**MCP Command:**
[tool]({ [params] })

**MCP Response:**
```json
[Paste actual MCP output here - DO NOT summarize]
```

**Actual:** [What DID happen based on MCP output]

**Result:** ✅ PASS (matches expected) | ❌ FAIL (bug found)
```

**GATE:** Only proceed to Phase 2 after ALL test cases documented with MCP evidence.

---

### PHASE 2: DIAGNOSE (Code Reading Allowed)

**Goal:** For each bug found in Phase 1, identify root cause in code.

**For EACH bug from Phase 1:**
- [ ] Read relevant source file
- [ ] Identify buggy code (file, line number, snippet)
- [ ] Document root cause

**Phase 2 Output Format (REQUIRED for each bug):**
```
### Bug #N: [Title from Phase 1]

**Source File:** `path/to/file.ts`
**Line:** XXX

**Buggy Code:**
```typescript
[exact code snippet]
```

**Root Cause:** [Why this code causes the observed behavior]

**Proposed Fix:** [What needs to change]
```

**GATE:** Only proceed to Phase 3 after ALL bugs diagnosed with code evidence.

---

### PHASE 3: FIX AND VERIFY

**Goal:** Fix each bug and verify with MCP.

**For EACH bug:**
- [ ] Apply the fix using Edit tool
- [ ] Re-run the SAME MCP test from Phase 1
- [ ] Confirm actual now matches expected
- [ ] Document verification

**Phase 3 Output Format (REQUIRED for each fix):**
```
### Fix #N: [Bug Title]

**Change Made:**
File: `path/to/file.ts`
```typescript
// Before:
[old code]

// After:
[new code]
```

**Verification MCP Command:**
[same command from Phase 1]

**Verification MCP Response:**
```json
[Paste actual MCP output AFTER fix]
```

**Verified:** ✅ Actual now matches expected
```

**GATE:** All bugs must have verification MCP output showing the fix works.

---

### Anti-Patterns (Will Cause Rejection)

| Anti-Pattern | Why It's Wrong | Correct Approach |
|--------------|----------------|------------------|
| Reading code in Phase 1 | Skips observation, leads to assumptions | Complete ALL MCP tests first |
| Summarizing MCP output | Loses evidence, can't verify | Paste actual JSON response |
| Fixing without verification | Don't know if fix worked | Re-run MCP test after each fix |
| "Found 7 bugs" without evidence | No proof bugs exist | Each bug needs MCP output |
| Guessing expected behavior | False positives | Check spec or ask user first |
| Skipping test cases | May miss bugs | Execute ALL test cases from spec |

---

## Agent discipline (read first)

### CRITICAL: Observe First, Fix Second

**Before making ANY code changes for UI bugs, use MCP to observe what's actually happening.**

Bad pattern (wastes time):
```
1. User reports bug → Agent hypothesizes cause → Agent makes code change → Bug still exists → Repeat
```

Good pattern (efficient):
```
1. User reports bug
2. Agent uses MCP to reproduce: drive({ keys: [...] })
3. Agent captures state diff: diff_state({ keys: [...], watch_hids: [...] })
4. Agent sees EXACTLY what changed (e.g., scroll position, translation)
5. Agent makes ONE targeted fix
6. Agent verifies fix with MCP
```

### CRITICAL: Complete the Debug Loop (OBSERVE → FIX → VERIFY)

**Do NOT just report bugs. You must:**
1. **OBSERVE** via MCP - `get_state()`, `drive()`, `logs({ action: "errors" })`
2. **FIX** the bug - edit the file
3. **VERIFY** via MCP - navigate back, test same scenario, confirm fixed

**Bad (incomplete):**
```
Agent: "Found 3 bugs. Here's what needs to be fixed..."
→ User has to do the work
```

**Good (complete):**
```
Agent: "Found bug via MCP. Fixed it. Verified via MCP - working now."
```

### A/B Testing Workflow (Fix Verification)

**Always verify fixes with proper A/B testing to prove causation:**

```text
1. REPRODUCE WITHOUT FIX
   - Remove/comment out fix code
   - Rebuild, reload app
   - Reproduce bug via MCP: drive({ keys: [...] })
   - Capture broken state: get_view_details({ _hid, isFullObject: true })

2. APPLY FIX
   - Add fix code
   - Rebuild, reload
   - Same MCP sequence → verify works

3. REMOVE FIX (critical)
   - Comment out fix again
   - Reproduce → should break again
   - This confirms fix is responsible

4. RESTORE FIX permanently
```

**Why:** Intermittent bugs may seem fixed due to timing. A/B testing proves causation, not coincidence.

### Check Console Errors FIRST

When something doesn't work:
```text
logs({ action: "errors" })
→ "TypeError: Cannot read property 'x' of undefined at Line 42"
```
Console errors often reveal root cause faster than state inspection.

### CollectionView Debugging Checklist

When debugging a CollectionView, check these systematically:

| Check | MCP Command | What to Look For |
|-------|-------------|------------------|
| **1. Cell content** | `get_collection_view_details({ focusedIndices: [0,0] })` | Is `titleLabel.text` empty? Missing data binding? |
| **2. Row consistency** | `get_collection_view()` → compare all rows | Does one row have different `settingsKey`? Different cell count? |
| **3. Navigation all rows** | `drive()` down to row 3+, then left | Does left nav work from ALL rows, not just row 0? |
| **4. Counter accuracy** | Compare debug label vs actual state | If label says "Scroll: 4" but you pressed Down 2x, it's counting 2x |
| **5. State after blur** | Leave CV, return, check state | Did counters/indices reset? Or stuck with stale values? |

**Common mistakes:**
- Saying "not updating" when value IS changing but incorrectly (2x, wrong direction)
- Testing navigation from row 0 only (bugs often manifest at row 3+)
- Not checking actual cell TEXT content (data binding bugs show empty titles)

**Data binding bugs:**
```text
# Cell title shows empty - check the binding
get_collection_view_details({ focusedIndices: [0,0] })
→ titleLabel.text: ""  # Empty!

# Compare to item data
→ items[0]: { id: "x", title: "Movie 1", imageUrl: "..." }

# If cell expects ${data.name} but item has "title" → empty label
```

### CV Row Debugging Workflows (from 50-test session)

**Case 1: Row not showing up**

```text
# Step 1: Check row visibility and translation
diff_state({
  keys: ["Down"],
  watch_cv_rows: [targetRowIndex - 1, targetRowIndex, targetRowIndex + 1],
  format: "table"
})

# Look for in output:
# - isOnScreen: ON or off?
# - translation: Is Y position reasonable?
# - height: Is it 0? (config bug)
# - visible: Is it false?

# Step 2: If row shows [POOLED] marker, it's being recycled
# Check if row index is within visible window

# Step 3: Check config for height: 0 bug
scan_config({ configPath: "/path/to/app.config.json" })
→ Look for: { "type": "height_zero", "location": "rows.X" }
```

**Case 2: Custom row at wrong position during scroll**

```text
# Step 1: Capture animation frames to see exact movement
diff_state({
  keys: ["Down", "Down", "Down"],
  timeline: true,
  animation_frames: true,
  watch_cv_rows: [customRowIndex - 2, customRowIndex - 1, customRowIndex, customRowIndex + 1],
  format: "table"
})

# Step 2: Compare Δy (delta Y) values
# Normal rows should have consistent Δy (e.g., -490)
# Custom row with different Δy = position calculation bug

# Example output analysis:
#   Row 5 (normal):  Δy=-490  ✓
#   Row 6 (custom):  Δy=-245  ✗ Wrong! Should match others
#   Row 7 (normal):  Δy=-490  ✓

# Step 3: If animation_frames shows isImmediateJump: true
# The custom row isn't animating smoothly - check animation setup

# Step 4: Read the custom row class code
# Look for: hardcoded heights, missing layout calculations,
# getRowHeight() returning wrong value
```

**Key insight from testing:** `diff_state` is the workhorse tool - used for 90%+ of CV debugging. Average 1.12 MCP calls per test when using high-level tools efficiently.

### View Not Rendering? Check This

| Symptom | Tool | Look for |
|---------|------|----------|
| Blank view | `get_view_details({ isFullObject: true })` | `_viewPhase: 0`, `children: []` |
| Console errors | `logs({ action: "errors" })` | Runtime exceptions |
| Code issue | Read source | `@state private` fields (must be public!) |

**Common cause:** `@state private` fields — code generator can't include them → view never initializes.

### Focus Event Handler Debugging

When debugging focus indicator bugs (wrong view shows focus, multiple focus indicators):

**`event.view` vs `event.focusTarget` (CRITICAL)**

In `FocusChildChangeEvent`:
- **`event.view`** = the parent view that detected the focus change (NOT the focused view)
- **`event.focusTarget`** = the actual view that now has focus

```typescript
// BAD — checks wrong property
.onFocusedChildChange((event) => {
  if (ICON_BUTTON_IDS[event.view.id]) { ... }  // event.view is parent!
})

// GOOD — checks the actual focused view
.onFocusedChildChange((event) => {
  if (ICON_BUTTON_IDS[event.focusTarget.id]) { ... }
})
```

**Parent handlers can override child handlers:**

Events bubble up. A child's handler fires first, then parent's handler fires and can undo child's work:
```text
Child handler: focusIndicator.visible = false ✓
Parent handler: focusIndicator.visible = true (unconditionally) ✗
→ Bug: indicator visible when it shouldn't be
```

**Fix:** Add guards in parent handlers to check what child already handled.

**`getSubView()` deep search:**

Nested views require the second parameter:
```typescript
// BAD — returns undefined for nested views
const focusGroup = this.getSubView('focusIndicatorGroup');

// GOOD — searches entire subtree
const focusGroup = this.getSubView('focusIndicatorGroup', true);
```

**MCP debugging workflow for focus bugs:**

```text
1. get_view_details({ _hid: "focusIndicatorHid", isFullObject: true })
   → Check: visible: true when it should be false?

2. set_view_property({ _hid: "focusIndicatorHid", property: "visible", value: false })
   → Manually test: does setting it fix the visual bug?

3. If step 2 works → the bug is in code that sets visible = true
   → Read onFocusedChildChange handlers, check event.view vs event.focusTarget
```

**Property history with blame attribution:**

Use `include_history` to see recent property changes with handler blame:

```text
get_view_details({ _hid: "focusIndicator", include_history: true, format: "table" })

## View: focusIndicatorGroup (3456)

### Current State
visible: true, opacity: 1

### Recent Changes (last 5)
┌───────────┬──────────┬─────────────┬─────────────────────────────────────────┐
│ Time      │ Property │ Old → New   │ Blame                                   │
├───────────┼──────────┼─────────────┼─────────────────────────────────────────┤
│ +0ms      │ visible  │ true→false  │ onFocusedChildChange on bottomRow       │
│ +2ms      │ visible  │ false→true  │ onFocusedChildChange on keyboardWrapper │ ← OVERRIDE
│ +50ms     │ opacity  │ 1→0         │ setState                                │
└───────────┴──────────┴─────────────┴─────────────────────────────────────────┘
```

This shows exactly **who** changed **what** and **when**, making it easy to spot when a parent handler overwrites a child handler's changes.

### trace_handlers Interpretation (CRITICAL for finding missing code)

**Available handlers to trace:**

| Handler | Use Case |
|---------|----------|
| `onFocusedChildChange` | Focus moves within children (default) |
| `onKeyEvent` | Remote key presses (default) |
| `onFocus` | View gains focus (default) |
| `onBlur` | View loses focus (default) |
| `onMount` | View mounted - for lifecycle issues |
| `onUnmount` | View unmounted - for cleanup issues |
| `onAppear` | View becomes visible |
| `onDisappear` | View becomes invisible |

**Output formats:**

| Format | Use Case |
|--------|----------|
| `json` | Machine-readable, for parsing |
| `table` | ANSI-colored table with box-drawing, best for terminal |
| `markdown` | Documentation-friendly, for reports |

**Use `trace_handlers` to see which handlers fire and what they change:**

```text
# Focus debugging with table output (recommended)
trace_handlers({
  keys: ["Down", "Right"],
  watch_hids: ["<parent_hid>", "<button_hid>"],
  handlers: ["onFocusedChildChange", "onBlur", "onFocus"],
  format: "table"
})

# Lifecycle debugging (view not rendering)
trace_handlers({
  keys: [],
  watch_hids: ["<view_hid>"],
  handlers: ["onMount", "onUnmount"],
  format: "markdown"
})
```

**Key insight: Handler fires but shows NO property changes = missing code**

```text
# Example trace output (table format shows override detection):
╔══════════════════════════════════════════════════════════════════════════════╗
║ trace_handlers: Right                                                        ║
╚══════════════════════════════════════════════════════════════════════════════╝

┌─ Handler Chain (child → parent bubbling) ────────────────────────────────────┐
│ 1. +0ms  │ onFocusedChildChange on bottomRow (1234)                          │
│          │   event.view = bottomRow (1234) ← NOT the focused view!           │
│          │   event.focusTarget = deleteButton (5678) ← actually focused      │
│          │   WROTE: visible = false (on focusIndicator)                      │
│ 2. +2ms  │ onFocusedChildChange on keyboardWrapper (9012)                    │
│          │   WROTE: visible = true (on focusIndicator) ← OVERRIDE!           │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Override detection:** The table format highlights when a parent handler overwrites a property that a child handler already set — a common cause of focus indicator bugs.

```text
# Example trace output (markdown format):
### Event 3: onBlur
**+2830ms** | View: `GroupView` (id: keyboardWrapper, _hid: 1024)
*Duration: 0ms*
```

**Interpretation:**
- ✅ Handler fired (event recorded)
- ⚠️ "Duration: 0ms" with NO property changes listed
- ❌ If you expected visual state to reset (e.g., button colors), the handler is INCOMPLETE

**Common pattern: onBlur missing cleanup**

When focus leaves a component:
1. `onFocusedChildChange` set visual state (e.g., button color = white)
2. Focus moves away, `onBlur` fires
3. `onBlur` forgets to reset visual state → button stays white when it should be purple

**The fix pattern:**
```typescript
// INCOMPLETE - only hides focus indicator
.onBlur(() => {
  focusGroup.visible = false;
})

// COMPLETE - also resets button state
.onBlur(() => {
  focusGroup.visible = false;
  if (this.lastFocusedButtonId) {
    this.setButtonFocusState(this.lastFocusedButtonId, false);
    this.lastFocusedButtonId = undefined;
  }
})
```

**Debugging workflow with trace_handlers:**

```text
1. trace_handlers({ keys: [...], watch_hids: [...], handlers: ["onBlur", "onFocusedChildChange"] })

2. Check output for each handler:
   - Did it fire? (event recorded)
   - Did it change properties? (property changes listed)

3. If handler fired but NO changes when you expected changes:
   → Read the handler code → Find missing cleanup logic

4. Verify fix:
   - Run same trace_handlers sequence
   - Now property changes should appear (e.g., "color: #ffffff → #652f9f")
```

**Limitation:** MCP tools show WHAT state is, not HOW handlers executed. For handler bugs, combine MCP state inspection with code reading.

Full rules live in **`.cursor/rules/hosanna-debugger-mcp.mdc`** (including section 15 **Reference**, which replaces the removed `docs/ui/navigation-and-remote-debug.md`). Framework vs debugger detail is canonical in **`.cursor/rules/architecture.mdc`** (*Navigation vs remote debugger*).

In short:

| Do | Avoid |
|----|--------|
| **Start** with `get_state()` to understand context (focus, screen, CV indices) | Navigating blind without knowing current screen/tab/focus |
| **One** action, then **one** verify (`get_state()` for focus + CV + context) | Chaining every inspection tool after every key |
| **Example `id`s** (hosanna-channel sample — see below; not a contract for all apps) + **`navigate_to_view`** when you have `_hid` | **`find_and_navigate`** for **side menu text**; for **CV row titles** (`rowLabel` / `cellTitle`) use **`get_collection_view`** or an MCP server that includes **CollectionView fallback** in `find_and_navigate` (hosanna-tools rebuild) |
| **Find rows by name**: `get_collection_view` → find row with matching `rowLabel` → note **index** → calculate `Down` presses | Guessing row indices; using wrong index math |
| **Nth item = index N-1**: "5th item" = index 4 = **4** × `Right` from cell 0 | "5th item" = 5 × `Right` (overshoots by 1) |
| **Framework navigation** (section 15 in **hosanna-debugger-mcp.mdc**): tab/stack/dialog vs leaf **`get_state().focus`**; **`Back` N** = verify after bursts, not assumed **`pop()`** count | Treating focus field as full app navigation state |
| **`get_view_hierarchy` once** to resolve `_hid` if keys/search failed | Dumping hierarchy "just in case" |
| **Short** key bursts (1–5), then verify | **10+ `Down`** without a plan (focus can jump to side menu / springboard) |
| **Key delays ≥300ms** for reliable reproduction | **30-50ms** causes missed keys, app disconnects |
| **Check `logs({ action: "errors" })` when things break** | Guessing without checking console |
| **Complete the loop: OBSERVE → FIX → VERIFY** | Just reporting bugs without fixing them |
| If **`navigate_to_view` times out**, run **`get_state()` once** and stop if focus is correct | Blind retries on timeout |
| **Stop if state repeats** — same focus/CV snapshot twice after the same action → change strategy; max **2–3** identical cycles | Infinite **`Down`** / repeat **`get_collection_view`** |
| **“Nth item”** = index **`n−1`** = **`n−1`** × **`Right`** from column 0 | **`Right` × n** (overshoots) |
| Define **“last row”** (search grid vs **`relatedContent`** rail) before long key chains | Ambiguous goal + blind keys |
| **`type_text` timeout** → unverified; confirm or use **`type_literal_keys`** | Assuming text applied |

**Default tool budget:** about **2–4** MCP calls per simple request; more is fine when tracing a full flow or investigating a failure.

**User says stop / you’re in a loop:** halt MCP use immediately for that request.

---

## Prerequisites

1. **MCP connected** — In Cursor, `hosanna-debugger` may be configured in `.cursor/mcp.json` (e.g. `hosanna-mcp`). Else use your team's docs (`hst run:debugger` + `hst run:mcp`).
2. **App running** with remote debug enabled (`debug-flags.dev.json`: `remoteDebug.isEnabled`, correct `host`).
3. **After changing hosanna-ui debugger protocol** — Rebuild the **hosanna-tools** repo (`npm run build` in `@tantawowa/hosanna-tools`) so `hosanna-mcp` includes new `RemoteDebugCommand` values and tools; **restart** the MCP server / Cursor. The main **hosanna-ui** app rebuild alone does not refresh the MCP binary.
4. **Roku-only tools** — `configure_roku_device`, telnet logs, ECP screenshots need device IP (and dev password for screenshots).

**Check connectivity:** `get_connected_apps` — if it fails, the proxy/MCP or app connection is not ready.

---

## Quick start (high-level tools)

```text
1. health()                          → ALWAYS FIRST: verify debugger connected
2. verify_on_screen({ expectedScreen: "HomeScreen" })  → CRITICAL: verify correct screen
3. get_state()                       → focus, context, CV indices in ONE call
4. go_to({ target: "Movies" })       → auto-navigate to target row/view
5. drive({ keys: ["Right","Select"]}) → send keys with before/after capture
6. check({ type: "focus", expected: "trailerBtn" }) → verify state
```

**Navigate to new screen with path recording:**
```text
1. start_navigation_session({ targetScreen: "DetailsScreen" })
2. navigate_to_target({ button: "Movie", expectedScreen: "DetailsScreen" })
3. stop_navigation_session()  → saves path for replay

# After app restart:
replay_navigation({ targetScreen: "DetailsScreen" })
```

**Debugging with logs:**
```text
1. logs({ action: "clear" })         → start fresh
2. drive({ keys: ["Select"], capture_logs: true }) → navigate + capture errors
3. logs({ action: "analyze" })       → get error summary and suggestions
```

**Alternative (low-level):**
```text
1. get_connected_apps()              → pick appId (e.g. "example") if multiple
2. get_state({ appId })              → current focus (check focus field)
3. send_key_sequence({ keys, delayMs: 250 }) → drive UI
4. get_state({ appId })              → verify
```

Use **`get_view_hierarchy`** or **`get_screen_state`** when you need structure or collection snapshots—not on every turn.

Pass **`appId`** when more than one app is connected.

---

## Example view ids (hosanna-channel sample only)

Other Hosanna apps use different trees and ids — use one hierarchy read for unknown apps.

| Area | Source file | Example `id` values |
|------|----------------|---------------------|
| Side menu tabs | `HosannaChannelApp.ts` | `search`, `home`, `movies`, `tvSeries`, `liveTV`, `premium`, `freeTV`, `categories` |
| Details overlay | `HosannaChannelDetailsScreen.ts` | `trailerBtn`, `saveBtn`, `relatedContent`, `detailsScrollView`, `subscriptionBtn` (when shown) |

**`_hid`** is **per session** — resolve with **one** hierarchy read or a prior MCP response; then use **`navigate_to_view({ id, _hid, appId })`**.

### Reference script (hosanna-channel example app, Movies → Documentaries → details → Categories)

**High-level approach:**
```text
1. get_state()                                    → understand current focus/screen
2. go_to({ target: "movies", select: true })      → navigate to Movies tab
3. go_to({ target: "Documentaries" })             → scroll to Documentaries row
4. drive({ keys: ["Right","Right","Right","Right","Select"] })  → 5th item + enter
5. check({ type: "focus", expected: "trailerBtn" }) → verify on details
6. drive({ keys: ["Back"] })                      → pop details, check stack decreased
7. go_to({ target: "categories", select: true })  → navigate to Categories tab
```

**Low-level approach (verified with `get_collection_view`):**

Tab order is in `HosannaChannelHomeScreen.ts` (`search` … `categories`).

1. **`Left`** from main grid → side menu (or start on menu).
2. **`Down`** from `home` → **`movies`** → **`Select`** loads Movies tab; **`Right`** → focus `collectionView`.
3. **`Down`** from row 0: **11 times** reaches **`Documentaries`** (`rowLabel`, row index **11**). Use **`get_collection_view`** if unsure — do not guess 12 vs 11.
4. **5th tile:** **`Right` × 4** (index 4), then **`Select`**.
5. **Details:** **`Right` × 4** walks **trailer → save → like → dislike → more**. **`Down`** may land **`subscriptionBtn`** before **`relatedContent`** — extra **`Down`** if needed. Related rail: **`Right` / `Left`** to scrub tiles (usually one row).
6. **`Back`** → Movies grid; **`Up`** to **row 0** (count from current `focusedRowIndex`).
7. **`Left`** → menu; **`Down` × 5** from **`movies`** → **`categories`** → **`Select`**, **`Right`** → grid.
8. **Categories** mock has **2 rows** — **`Down`** to last row; **`Right` / `Left`** to scrub; stop.

**CollectionView / grid automation:** **`get_collection_view`** lists all CVs; use **`get_state()`** to see **`focus._hid`**, then match the CV you intend before **`Down`**. See **`docs/remote-debugger.md`** and **`.cursor/rules/focus-navigation.mdc`** (e.g. GridGroup direct children).

---

## MCP tools (accurate shapes)

Names match the server; always check the live tool schema if unsure.

### Navigation

| Tool | Notes |
|------|--------|
| `send_key({ key, appId? })` | Keys: `Left`, `Right`, `Up`, `Down`, `Select`, `Back`, `Play`, … |
| `send_key_and_wait({ key, appId? })` | Single key; waits for stabilization |
| `send_key_sequence({ keys, delayMs?, appId? })` | Use **delayMs ≥ 250** (300+ on device) |
| `send_keys_and_wait` | Multi-key with per-step focus info (if available on server) |
| `navigate_to_view({ id, _hid, appId? })` | **Both** `id` and `_hid` required; may **timeout** — verify with `get_state()` |
| `navigate_to_view` timeout | **Not always failure** — confirm focus once before retrying |
| `deep_link({ viewId?, viewHid?, contentId?, appId? })` | If "view not found", prefer known ids/keys over spamming variants |
| `find_and_navigate({ query, navigate?, maxResults?, appId? })` | HS tree text/id/class first; if **no match**, may search **GetCollectionView** for `rowLabel`, row `label`, `cellTitle`, cell `label` (requires **rebuilt** `@tantawowa/hosanna-tools` MCP) |
| `get_debug_context({ appId? })` | Tab/Nav/dialog + top-bar hints (`GetDebugContext` on app); requires **hosanna-ui** handler + tools enum + **extension** allowlist |

### Inspection

| Tool | Notes |
|------|--------|
| `get_connected_apps()` | Lists apps and ports |
| `get_state({ appId? })` | Primary "where is focus?" — use `focus` field for focused view |
| `get_screen_state({ appId?, includeCollectionViews? })` | Focus + errors + collection snippets |
| `get_view_hierarchy({ appId? })` | Large — **last resort** for routine navigation |
| `get_view_details({ viewHid, isFullObject?, include_history?, format?, appId? })` | Single view; `include_history: true` shows recent property changes with blame |
| `find_views_by_type({ typeName, appId? })` | Component class name |
| `get_view_load_state({ viewHid, appId? })` | Loading / skeleton |
| `get_errors({ appId? })` | View-reported errors |
| `wait_for_view({ viewHid, timeoutMs?, appId? })` | Poll until `_hid` exists |

### CollectionView

| Tool | Notes |
|------|--------|
| `get_collection_view({ appId? })` | Metadata + rows; **`hosanna-mcp`** may add **`mcpSerializedRowCount`** / **`mcpRowsTruncatedInPayload`** (hosanna-tools) |
| `get_collection_view_details({ _hid, appId? })` | Deep state for a specific CV `_hid` (e.g. `relatedContent`) |

Use **`get_collection_view`** to count **cells in a row** (then **`Right` × n** for "last item in row"). If **`mcpSerializedRowCount > 1`** (when present) but **`Down`** never changes **`focusedRowIndex`**, stop repeating **`Down`** — verify with **`get_state()`** (see **`.cursor/rules/hosanna-debugger-mcp.mdc`** section 14).

### Assertions

| Tool | Notes |
|------|--------|
| `assert_focused_view({ expected_hid, appId? })` | Verify focus is on expected view |
| `assert_view_visible({ hid, expected, appId? })` | Check view visibility state |
| `assert_view_property({ hid, path, expected, operator?, appId? })` | Assert property (operators: `eq`, `neq`, `contains`, `gt`, `lt`, `matches`) |
| `assert_text_content({ hid, expected, exact?, appId? })` | Verify text content |
| `assert_cv_focus({ cv_hid, expected_row, expected_cell?, appId? })` | Check CollectionView focus position |
| `assert_screen({ expected_screen_id, appId? })` | Verify current screen |
| `assert_tab_selected({ expected_tab_id, appId? })` | Check selected tab |
| `assert_all({ assertions, stop_on_failure?, appId? })` | Run multiple assertions at once |

**Prefer assertions over manual inspection** — they return structured `{ passed, actual, expected, error? }` results.

### Batch Commands

| Tool | Notes |
|------|--------|
| `batch_commands({ commands, continue_on_error?, appId? })` | Execute multiple commands in one call; reduces round-trips |

Example: `batch_commands({ commands: [{ command: "GetFocusedView" }, { command: "GetDebugContext" }] })`

### Test Recording & Replay

| Tool | Notes |
|------|--------|
| `start_test_recording({ name, description?, appId? })` | Begin recording session |
| `record_step({ action_type, key?, keys?, ... })` | Add step (key, keys, navigate, wait, assertion); **auto-captures logs** |
| `stop_test_recording()` | End and save to `hosanna-ui/remote-debugging/test-recordings/` |
| `replay_test_recording({ recording_id, stop_on_failure?, step_delay_ms? })` | Re-execute steps and verify focus matches |
| `list_test_recordings()` | List all saved recordings |
| `get_test_recording({ recording_id })` | Get full recording details |
| `delete_test_recording({ recording_id })` | Remove a recording |

**Workflow:** Record → Stop → Replay later for regression testing. Logs auto-captured per step. See **`.cursor/rules/hosanna-debugger-mcp.mdc`** section 18.

**CRITICAL recording rules:**
- **NEVER call `record_step` in parallel.** Each `record_step` sends keys to the app and captures focus before/after. Parallel calls create race conditions where keys arrive in unpredictable order, producing recordings that fail on replay.
- **Always call `record_step` sequentially** — wait for each call to return before issuing the next.
- **Replay compares by stable `id`** (developer-assigned), not `_hid` (runtime-assigned). Recordings survive app reloads/rebuilds as long as view IDs don't change.
- **Verify focus after navigation steps** — if a step moves focus into a CollectionView, the exact cell position matters. Keep grid navigation minimal and predictable (e.g., one Down into grid, one Up out) to ensure replay matches.

### Console Logs & Debugging

**High-level `logs` tool** (preferred):

| Action | Purpose |
|--------|---------|
| `logs({ action: "get", limit?: 50 })` | Get recent logs |
| `logs({ action: "errors" })` | Get only errors/warnings |
| `logs({ action: "search", pattern: "VideoPlayer" })` | Search by regex |
| `logs({ action: "clear" })` | Clear log buffer |
| `logs({ action: "analyze" })` | **AI summary**: error patterns, sources, suggestions |

**Capture logs during navigation:**
```text
drive({ keys: ["Select"], capture_logs: true })
→ { before, after, logs: { errors: 1, messages: ["ERROR: null in X.bs:142"] } }
```

**Debugging workflow:**
```text
1. logs({ action: "clear" })                    → start fresh
2. drive({ keys: [...], capture_logs: true })   → reproduce issue
3. logs({ action: "analyze" })                  → get summary and suggestions
```

**Prerequisites (Roku):** `connect_roku_logs({ device_ip: "192.168.x.x" })` first.

**Low-level log tools** (for specific needs):

| Tool | Notes |
|------|--------|
| `connect_roku_logs({ device_ip, port? })` | Connect to Roku telnet console (port 8085) |
| `get_roku_logs({ limit? })` | Raw log buffer |
| `get_roku_errors()` | Errors and warnings only |
| `search_roku_logs({ pattern, caseSensitive? })` | Regex search |
| `clear_roku_logs()` | Clear buffer |
| `send_debugger_command({ command })` | BrightScript debugger: `bt`, `var`, `cont`, `step` |

---

## Complex navigation workflow

When handling multi-step navigation (e.g., "go to Movies, scroll to Documentaries, select 5th item"):

### Step 1: Understand current context FIRST

```text
batch_commands({
  commands: [
    { command: "GetFocusedView" },
    { command: "GetDebugContext" },
    { command: "GetCollectionView" }
  ]
})
```

### Step 2: Find row by name

In `GetCollectionView` response, look at `rows` array:
- Find row where `rowLabel` = "Documentaries"
- Note its **index** (e.g., 11)
- Current `focusedRowIndex` = where you are
- **Presses needed** = `targetIndex - focusedRowIndex`

### Step 3: Index math

| Goal | Index | Presses |
|------|-------|---------|
| "5th item" | 4 (0-based) | 4 × `Right` from cell 0 |
| "Last row" | `totalRowCount - 1` | `(totalRowCount - 1) - focusedRowIndex` × `Down` |
| "First item" | 0 | `focusedItemIndex` × `Left` |

### Step 4: Verify after each major step

| Phase | Verify |
|-------|--------|
| Tab switch | `get_debug_context` → `selectedTabId` |
| Enter grid from menu | `get_state().focus` shows CV/cell, not menu |
| Scroll to row | `focusedRowIndex` matches target |
| Scroll to cell | `focusedItemIndex` matches target |
| Enter details | `get_state().focus` shows details button |

### Step 5: If stuck

- Same state twice after same key → **STOP**, try different approach
- Unexpected view (menu instead of grid) → call `get_debug_context` to re-orient
- Max 3 retries per step

See **`.cursor/rules/hosanna-debugger-mcp.mdc`** section 16 for full workflow patterns.

---

## Understanding `Back` key

**`Back` pops a screen from the NavController stack** — not just "undo last key".

| Current State | `Back` Result |
|---------------|---------------|
| Pushed screen (details) | Screen **popped**, returns to previous screen |
| Root screen of tab | May exit tab or go to menu |
| Dialog open | Dismisses dialog |

**After `Back`, always re-check state:**
```text
1. send_key({ key: "Back" })
2. get_debug_context → verify activeTabNavStackDepth decreased
3. get_state() → confirm you're on expected screen
4. get_collection_view → get CURRENT indices (may differ from before!)
```

**Never assume** you're at the same CV position after `Back` — focus restoration may place you on a different cell/row.

---

## Details screen (`HosannaChannelDetailsScreen`)

- Initial focus is usually **`trailerBtn`**.
- **`Down`** order: may include **`subscriptionBtn`** before **`relatedContent`** when subscription UI is present.
- **`relatedContent`** is typically **one horizontal row** ("You May Also Like"). "Last row" there usually means **last tile** → **`Right`**, not many **`Down`**.
- **`Select`** on a related tile may **not** change **`get_state().focus`** (handler may play, no-op, or navigate async). **Verify** if the user expects a second screen.

---

## Roku-specific

After `configure_roku_device` + `connect_roku_logs`: `get_roku_logs`, `get_roku_errors`, `search_roku_logs`, `send_debugger_command`, `take_screenshot`, etc. See `docs/remote-debugger.md`.

---

## Common flows (concise)

### Focus regression

`get_state()` → `send_key_and_wait` → `get_state()` → optional `get_view_details` on the stuck view.

### CollectionView "last item in row"

`get_collection_view` → count cells in row → `send_key_sequence` with **`Right` × (n − 1)**.

### "Scroll to bottom" on a screen with a ScrollView + related rail

Short **`Down`** steps with **`get_state()`** until **`relatedContent`**; then **`Right`** to last tile—avoid long blind **`Down`** chains.

### Automated test with assertions

```text
send_key_and_wait({ key: "Down" })
assert_focused_view({ expected_hid: "settings-btn" })
send_key_and_wait({ key: "Select" })
assert_screen({ expected_screen_id: "settings-screen" })
```

### Record and replay a navigation flow

**IMPORTANT: Always call `record_step` ONE AT A TIME — never in parallel.** Parallel calls create race conditions where keys arrive out of order, producing recordings that fail on replay.

```text
start_test_recording({ name: "Home to Settings" })
record_step({ action_type: "key", key: "Down" })      # wait for response
record_step({ action_type: "key", key: "Select" })     # wait for response
stop_test_recording()
# Later (even after app rebuild / hot reload)...
replay_test_recording({ recording_id: "rec_..." })
# Replay compares by stable view `id`, not runtime `_hid`
```

### Batch inspection (reduce round-trips)

```text
batch_commands({
  commands: [
    { command: "GetFocusedView" },
    { command: "GetDebugContext" },
    { command: "GetCollectionView" }
  ]
})
```

---

## Troubleshooting

| Symptom | Check |
|---------|--------|
| No connected apps | Proxy, `remoteDebug`, app running |
| `navigate_to_view` timeout | `get_state()` once; often still succeeded |
| `find_and_navigate` empty | Use tab **`id`** + **`navigate_to_view`**, or keys |
| Focus jumped to menu / springboard | Too many **`Down`** / accidental **`Back`** |
| Tools not visible in session | MCP loads at session start - restart editor |
| Tool returns null for focus/state | Response `message` field not being parsed |
| `go_to` can't find target | Target ID not in hierarchy - use `drive()` with keys |
| Recording focus is null | Known bug - keys work, focus tracking needs fix |
| Button/view stays visually focused after blur | Use `trace_handlers` on parent → if `onBlur` fires with no property changes, handler is missing cleanup code |
| Multiple views appear focused | Check `onFocusedChildChange` uses `event.focusTarget` (not `event.view`); check `onBlur` resets visual state |

## Session Startup Sequence (CRITICAL)

**Always start every debug session with:**

```text
1. health()                                  → Verify proxy + apps connected
2. verify_on_screen({ expectedScreen: "..." }) → Verify on correct screen
3. get_state()                               → Understand where you are
```

**If wrong screen:**
```text
navigate_to_target({ button: "...", expectedScreen: "TargetScreen" })
```

**After app restart (replay saved path):**
```text
replay_navigation({ targetScreen: "TargetScreen" })
verify_on_screen({ expectedScreen: "TargetScreen" })
```

**If `health()` fails:** Run `hst run:debugger` to start the proxy.

## Lessons Learned

### Insights from 50-Test Session (Phase 1, 2, 3)

**Tool efficiency:**
- `diff_state` is the workhorse - used for 90%+ of debugging
- `get_state` first, always - establishes baseline before navigation
- Average **1.12 MCP calls per test** when using high-level tools
- Timeline mode is essential - makes multi-key sequences debuggable

**Key findings:**
| Finding | Implication |
|---------|-------------|
| "No changes" is valid | Doesn't mean failure - focus may be trapped or already at destination |
| 200ms delay works | Fast input doesn't drop keys on web; 300ms safer for Roku |
| Position preserved | CV indices survive push/pop screen cycles |
| Boundary detection | Works correctly at edges (row 0/13, cell 0/17) |
| Leaf views have no handlers | Use `trace_handlers` on parent/composite views, not leaf buttons |

**Recommended tool pattern:**
```text
ToolSearch → get_state → diff_state (repeat as needed) → fix → verify
```

### Common Mistakes

1. **Not calling `health()` first** - Wastes time if proxy/app isn't connected
2. **Assuming menu order** - Don't assume `home→search`. Query with `get_state()` first
3. **Using 3 separate calls** - Use `get_state()` instead of `get_focused_view` + `get_debug_context` + `get_collection_view`
4. **Ignoring `screen_changed`** - If true, stack depth changed (screen pushed/popped)
5. **Not verifying after `Back`** - Focus may land on different cell/row than before
6. **Long key sequences** - Max 3-5 keys, then verify state
7. **Not using trace_handlers to find missing code** - If visual state is stuck (e.g., button stays white when unfocused), use `trace_handlers` on the parent view. Handler fires with NO property changes = handler is missing cleanup code
8. **Checking view details without tracing handlers first** - For focus indicator bugs, `trace_handlers` reveals if `onBlur`/`onFocusedChildChange` fired but didn't reset state. This finds missing code faster than manually comparing colors

### CRITICAL: Always Cross-Reference MCP State with Code Structure

**The #1 rule for efficient navigation:**

```text
MCP tells you WHERE you are → Code tells you HOW to move
```

**The Pattern (ALWAYS follow this):**

```text
1. MCP: get_view_details({ _hid }) or get_state()
   → "text": "Sample Apps", "_hid": "101"
   → You now know WHAT is focused

2. CODE: Read the view's getViews() structure
   → GridGroup(...).columns(2)
   → You now know HOW navigation works

3. NAVIGATE: Based on BOTH pieces of information
   → "Debug" is in column 2, so press Right, not Down
```

**Why This Works:**

| MCP Only | Code Only | MCP + Code |
|----------|-----------|------------|
| Know you're on "Sample Apps" | Know there's a 2-column grid | Know "Debug" is Right of "Sample Apps" |
| Don't know layout structure | Don't know current position | Navigate directly to target |
| Spam keys hoping to find target | Guess starting position | One purposeful key press |

**Quick Reference - When navigating any screen:**
1. `get_view_details()` → Check `text` and `id` properties
2. `Glob` + `Read` → Find the screen's `.ts` file, read `getViews()`
3. Compare → Match focused element to code structure
4. Navigate → Use correct keys based on layout

### MANDATORY: Verify Before Select (NEVER SKIP)

**NEVER press Select without FIRST confirming you're on the correct target.**

```text
BEFORE pressing Select:
1. get_view_details({ _hid: <focused_view> })
2. Check the "text" property
3. Does it EXACTLY match your target?
   - YES → Press Select
   - NO → Navigate to find correct button FIRST
```

**WRONG (opens wrong screen):**
```text
Task: Navigate to "Agentic Debugging Rig"
❌ drive({ keys: ["Down", "Down", "Select"] })
→ Opens "Variable Size Scrollable" instead!
```

**CORRECT (verifies first):**
```text
Task: Navigate to "Agentic Debugging Rig"
✅ get_view_details() → "text": "Variable Size Scrollable" ← NOT target!
✅ drive({ keys: ["Up", "Right"] }) → keep navigating
✅ get_view_details() → "text": "Agentic Debugging Rig" ← MATCHES!
✅ drive({ keys: ["Select"] }) → NOW safe to press
```

**Checklist (MANDATORY before every Select):**
- [ ] Called `get_view_details()` on current focus
- [ ] Checked `text` property in response
- [ ] Text EXACTLY matches intended target
- [ ] ONLY THEN press Select

### Navigation Anti-Patterns (AVOID THESE)

| Anti-Pattern | Why It Fails | Correct Approach |
|--------------|--------------|------------------|
| **Blind Up/Down/Left/Right spam** | Don't know where you're navigating to | Use `get_view_details()` to check `text` property first |
| **Assuming Down goes to next item** | GridGroups may have multiple columns | Read code to understand grid layout (e.g., 2 columns) |
| **Not checking current position** | Can't navigate purposefully if you don't know where you are | Always call `get_view_details({ _hid })` when lost |
| **Ignoring `text` property** | The button's text tells you exactly what it is | Check `text` in view details: `"text": "Debug"` |
| **Guessing navigation patterns** | Different layouts have different key mappings | Read `getViews()` code to understand structure |

### The Key Insight: MCP Shows WHERE, Code Shows HOW

```text
1. STUCK: Don't know where I am in springboard

2. USE MCP: get_view_details({ _hid: "101" })
   → Response: { "text": "Sample Apps", ... }
   → NOW I KNOW: I'm on the "Sample Apps" section button

3. READ CODE: SpringboardScreen.ts line 83
   → .columns(allSections.length > 7 ? 2 : 1)
   → NOW I UNDERSTAND: 2-column grid, "Debug" is RIGHT, not DOWN

4. NAVIGATE PURPOSEFULLY: drive({ keys: ["Right"] })
   → Response: { "text": "Debug" }
   → Success!
```

### Grid Layout Rules

| Layout Type | Code Pattern | Navigation |
|-------------|--------------|------------|
| **Single column** | `.columns(1)` or no columns | Down = next item |
| **2+ columns** | `.columns(N)` | Down = next ROW, Right = next COLUMN |
| **HGroup** | `HGroup([left, right])` | Right moves between children |
| **VGroup** | `VGroup([top, bottom])` | Down moves between children |

### When Navigation Fails: Checklist

1. **STOP** - Don't keep pressing random keys
2. **CHECK** - `get_view_details({ _hid })` → What's the `text` property?
3. **READ** - Find the view's code, look at `getViews()` structure
4. **UNDERSTAND** - Is it a grid? How many columns? HGroup or VGroup?
5. **NAVIGATE** - Now send the correct key based on layout understanding

### Response Parsing Pattern

WebSocket responses wrap data in `message` as JSON string:
```javascript
// Response: { message: "{\"id\":\"cv\",\"_hid\":\"434\"}" }
// Parse: JSON.parse(response.message) → { id: "cv", _hid: "434" }
```

### MCP Configuration

| Editor | Config Location |
|--------|-----------------|
| Cursor | `.cursor/mcp.json` (project) |
| Claude Code | `~/.claude/mcp.json` (global) |

**After config change:** Must restart editor - MCP loads at session start only.

### Direct HTTP Testing (Bypass MCP)

Useful when debugging MCP tools themselves:
```bash
curl http://localhost:59150/tools/health
curl "http://localhost:59150/tools/get_state?appId=example"
```

---

---

## WHEN TO ASK THE USER (The 2-3 Rule)

**Good agents ask INFORMED questions based on what they've already discovered.**

### The 2-3 Rule

```text
Attempt 1: Try the obvious approach → Document what happened
Attempt 2: Try an alternative approach → Document what happened
Attempt 3: If still stuck → ASK with full context from attempts 1 & 2
```

### How to Ask Effectively

**Pattern: CONTEXT → WHAT YOU TRIED → SPECIFIC QUESTION**

| Agent Discovers | Good Question (Informed) | Bad Question (Lazy) |
|-----------------|--------------------------|---------------------|
| Cell text is empty, config uses `${data.title}` | "Cell uses `${data.title}` but shows empty. I checked item data has: id, title, imageUrl. What fields does the actual runtime data object have?" | "Why is the cell empty?" |
| Focus blocked at row 3 in findNextFocusable | "findNextFocusable blocks Left at row >= 3. I traced this to line 42. Is this intentional UX or a bug?" | "Navigation doesn't work" |
| Two config keys: agenticDebug vs agenticDebugEven | "Even rows use settingsKey 'rows.agenticDebugEven'. Odd rows use 'rows.agenticDebug'. Intentional styling difference or bug?" | "Which config should I use?" |
| navigate_to_target lands on wrong screen 3x | "Tried navigate_to_target 3x, all land on VariableSizeRig. Springboard has 2-column grid. What's the correct path to AgenticDebuggingRig?" | "Navigation isn't working" |

### When to Ask

- **Same action fails 2-3 times** with different approaches
- **Unclear requirements** — spec doesn't define expected behavior
- **MCP tools not responding** — can't verify state
- **Multiple valid approaches exist** — need user preference
- **Unfamiliar code patterns** — don't understand the architecture

### Signs of GOOD Questioning

- Question includes what agent already discovered (MCP state, code snippet)
- Question includes what agent already tried (which keys, which tools)
- Question asks for specific missing information
- Question helps agent make immediate progress after answer

### Signs of BAD Questioning

- Vague "what should I do?" questions
- Asking without trying MCP tools first
- Not sharing context of what was discovered
- Asking about things agent could figure out with one more MCP call

### Example of an Informed Question

```text
EXCELLENT:
"I'm debugging Bug #6 (empty cell text). Here's what I found:

MCP get_collection_view_details() shows:
- titleLabel.text: '' (empty)
- item data: { id: 'x', title: 'Movie 1', imageUrl: '...' }

Config cells.agenticDebug uses: ${data.name}

The item has 'title' but config expects 'name'.
Should I change the config binding to ${data.title}, or is there a
different data source that has a 'name' field?"
```

This question:
1. Shows MCP evidence (what agent discovered)
2. Shows config analysis (what agent investigated)
3. Identifies the likely mismatch
4. Asks a specific yes/no decision question

---

## MANDATORY: Read Screen Structure Before Navigation

**The #1 skill for efficient navigation: understand screen structure from code BEFORE using MCP.**

### Why This Matters

| Approach | Result |
|----------|--------|
| MCP-only navigation | Blind key pressing, many retries, wrong screens opened |
| Code-first navigation | Calculate exact keys needed, navigate directly to target |

### The Workflow (ALWAYS follow)

```text
STEP 1: READ CODE - Understand the screen structure
  ├── Glob for the screen's .ts file
  ├── Read getViews() to understand layout hierarchy
  ├── Find layout types: GridGroup, HGroup, VGroup
  ├── Note grid dimensions (.columns(N))
  └── Note child order (determines indices)

STEP 2: USE MCP - Verify current position
  ├── get_state() or take_web_screenshot
  └── Confirm where focus is now

STEP 3: CALCULATE - Determine exact navigation keys
  ├── Use grid math for multi-column layouts
  └── Account for zone transitions (menu → content area)

STEP 4: NAVIGATE - Send keys purposefully
  └── Short bursts (3-5 keys), verify, continue

STEP 5: VERIFY - Confirm arrival before Select
  └── Screenshot or get_view_details() to confirm target
```

### What to Look For in Code

| Pattern in Code | Navigation Implication |
|-----------------|------------------------|
| `GridGroup([...]).columns(N)` | Multi-column grid: Down = next row, Right = next column |
| `HGroup([left, right])` | Horizontal: Right moves between children |
| `VGroup([top, bottom])` | Vertical: Down moves between children |
| `nextFocusMap: { [Key.Left]: 'menuId' }` | Directional overrides - key exits to specific view |
| `.isInitialFocus()` | Where focus lands when entering this container |
| Items in array order | Index 0, 1, 2... determines grid position |

### Grid Index Math (Universal)

For any N-column grid:
```text
Position → Index:  index = row × N + col
Index → Position:  row = index ÷ N,  col = index % N

Keys needed from (r1,c1) to (r2,c2):
  Down/Up:    |r2 - r1| presses
  Right/Left: |c2 - c1| presses
```

### Focus vs Committed State (Universal Pattern)

**Moving focus does NOT always change state!** Many screens require **Select** to commit:

| Screen Type | Focus Shows | Select Commits |
|-------------|-------------|----------------|
| Tab bars | Highlighted tab | Active tab (content changes) |
| Side menus | Highlighted item | Selected item (content area changes) |
| Filters | Highlighted option | Applied filter |
| Master-detail | Highlighted row | Detail panel content |

**Always check:** Does focus position (`get_state()`) match the visible content? If not, you need to press **Select**.

### Focus Memory Warning

When entering a container (grid, list, menu), focus may land on:
- **Previously focused index** (not always index 0)
- **Initial focus child** (set by `.isInitialFocus()`)

**Never assume** you're at index 0. Verify with MCP before calculating navigation keys.

### Zone Transitions

Many screens have multiple focus zones. Understand transitions:

```text
# Common patterns:
Left from content → menu/sidebar
Right from menu → content area
Left from col 0 → may exit zone or wrap
Select on item → may push new screen
```

**Read the code** to understand zone boundaries and what keys cross them.

---

## See also

- **`.cursor/rules/hosanna-debugger-mcp.mdc`** — agent tool budget and patterns
- **`docs/remote-debugger.md`** — MCP setup, tool list, examples
- **`/.cursor/rules/roku-debug.mdc`** — Roku logging and device notes
