---
name: debug-session
description: >-
  Hypothesis-driven debugging: instrument code with targeted remote.log() calls,
  reproduce the bug, collect filtered logs by session ID, analyze, fix or re-instrument.
---

# Debug Session Skill

Use this skill to **debug bugs through instrumented hypothesis testing**. You will instrument code with targeted `remote.log()` calls, collect only the relevant logs by session ID, analyze, and iterate until fixed.

---

## Before You Instrument: Check Existing MCP Tools First

Many bugs can be diagnosed with the existing hosanna-debugger MCP trace tools **without** custom instrumentation:

| Bug Type | Try First |
|----------|-----------|
| Focus/navigation | `diff_focus`, `get_focus_graph`, `trace_handlers` |
| State changes | `diff_state`, `get_state`, `get_view_details` |
| Rendering | `trace_render`, `take_web_screenshot` |
| View lifecycle | `inspect_lifecycle` |
| CollectionView | `trace_cv_rows`, `get_collection_view` |
| Performance | `perf_tracking`, `get_perf_report` |

**Only use custom instrumentation** when the trace tools don't capture the specific data you need (e.g., intermediate values in business logic, conditional branches, data transformations).

---

## Workflow

### Step 1: Hypothesize

Read the relevant code. Form a **specific, testable hypothesis** about the root cause.

Example: "The focus indicator disappears because `findNextFocusable` returns a child where `visible === false` after grid row navigation."

### Step 2: Generate Session ID

Generate a unique session ID for this debug pass:

Format: `dbg_` followed by 8 random hex characters (e.g., `dbg_a3f29bc1`).

This ID ties all instrumentation together and allows filtering.

### Step 3: Instrument

Add **3-10 targeted** `remote.log()` calls at key points that will confirm or reject your hypothesis.

**Import:**
```typescript
import { remote } from '@hs-src/hosanna-ui/lib/logging';
```

**Log call pattern:**
```typescript
remote.log({
  message: '<what is being observed>',
  data: { sid: '<sessionId>', <relevant values> }
});
```

**Placement guidelines:**
- Function entry with key parameter values
- Conditional branch taken (which path executed)
- State values before and after a mutation
- Event handler entry (was it called at all?)
- Return values from critical functions

**Example instrumentation:**
```typescript
// In GridGroup.findNextFocusable
remote.log({
  message: 'findNextFocusable entry',
  data: {
    sid: 'dbg_a3f29bc1',
    direction,
    childIndex,
    totalChildren: this.children.length
  }
});

// After computing next target
remote.log({
  message: 'findNextFocusable result',
  data: {
    sid: 'dbg_a3f29bc1',
    nextHid: next?._hid,
    nextVisible: next?.visible,
    nextCanFocus: next?.canReceiveFocus
  }
});
```

**Rules:**
- Always include `sid` in `data` for filtering
- Log actual values, not just "reached here"
- Keep it minimal — you can always add more in the next iteration
- Don't instrument inside tight loops or animation ticks

### Step 4: Clear Log Buffer

Call the MCP tool to start with a clean slate:

```
clear_app_logs
```

### Step 5: Reproduce

Either:
- **Ask the user** to perform the steps that trigger the bug
- **Drive via MCP** using `send_ecp_key`, `go_to`, `deep_link`, or other navigation tools

### Step 6: Collect

Retrieve only your instrumented logs:

```
get_app_logs({ sessionId: '<sessionId>' })
```

This returns only log entries where `data.sid` matches your session ID.

If you need pattern-based search instead:
```
search_app_logs({ pattern: '<sessionId>' })
```

### Step 7: Analyze

Compare the collected log data against your hypothesis:

- **Confirmed** — You now know the root cause. Proceed to Step 8.
- **Rejected** — The data contradicts your hypothesis. Remove current instrumentation, form a new hypothesis, go back to Step 1.
- **Inconclusive** — Need more data. Add additional instrumentation points (keep the existing ones if useful), go back to Step 4.

### Step 8: Fix

Apply the code fix based on your confirmed understanding of the root cause.

### Step 9: Clean Up (MANDATORY)

Remove ALL instrumentation added during this session:

1. **Remove all `remote.log()` calls** you added (grep for the session ID to find them all)
2. **Remove the import** if no other `remote.log()` calls exist in the file:
   ```typescript
   import { remote } from '@hs-src/hosanna-ui/lib/logging';
   ```
3. **Verify cleanup** — grep the entire codebase for the session ID to confirm nothing remains:
   ```
   grep -r '<sessionId>' src/
   ```

**Never leave instrumentation in the code after the session is complete.**

### Step 10: Verify Fix

Reproduce the original bug scenario to confirm the fix works. Use MCP tools (`diff_state`, `take_web_screenshot`, etc.) to verify.

---

## Multiple Iterations

If your first hypothesis is wrong, that's expected. The workflow is designed for iteration:

```
Hypothesis A → Instrument → Collect → Rejected
    ↓
Hypothesis B → Instrument → Collect → Inconclusive
    ↓
Hypothesis B (more data) → Instrument → Collect → Confirmed → Fix
```

Use the **same session ID** across iterations within one debug session so all logs are grouped. Remove stale instrumentation from rejected hypotheses before adding new ones.

---

## Native Roku and browser-emulator notes

`remote.log()` sends through the RemoteDebugClient WebSocket on native Roku and in its browser emulator. With a connected remote debugger, both execution paths deliver logs to the MCP server.

The `remote.log()` function requires the remote debug connection to be active. If not connected, logs fall back to `console.info` (visible in browser devtools or Roku telnet, but not via MCP).

---

## Quick Reference

| Action | Tool / Code |
|--------|------------|
| Import | `import { remote } from '@hs-src/hosanna-ui/lib/logging';` |
| Log | `remote.log({ message: '...', data: { sid: '<id>', ... } })` |
| Clear buffer | `clear_app_logs` MCP tool |
| Retrieve by session | `get_app_logs({ sessionId: '<id>' })` MCP tool |
| Search by pattern | `search_app_logs({ pattern: '...' })` MCP tool |
| Verify cleanup | `grep -r '<sessionId>' src/` |
