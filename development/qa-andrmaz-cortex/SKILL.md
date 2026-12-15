---
name: qa
description: >-
  Run a QA walkthrough against an issue's acceptance criteria using Chrome
  DevTools MCP (browser automation and CDP). Use for the SDLC Testing phase,
  or when the user asks for a QA walkthrough, browser verification, or
  acceptance walkthrough before shipping.
disable-model-invocation: true
---

# QA Walkthrough

Prove the issue's acceptance criteria from a user's perspective. Prefer the Chrome DevTools / browser MCP available in this session (navigate, snapshot, screenshot, CDP). Repository unit tests and `/code-review` are not a substitute for this walkthrough.

## 1. Build the walkthrough

From the issue body (and agent brief comments if present), list each acceptance criterion as a numbered step with:

- **Action**: what the user does
- **Expect**: observable result that would fail if the change is wrong
- **Surface**: URL/route, CLI, API, or "non-UI"

Prefer the smallest path that exercises the criterion end-to-end.

## 2. Choose the verification mode

| Change shape | Mode |
| --- | --- |
| User-visible web UI | **Browser**: start or use the local/preview app, walk steps with Chrome DevTools MCP |
| HTTP/API-only | **Request**: hit the running endpoint; use CDP Network when a browser client is involved |
| Docs, skills, agent guidance, or pure library with no runtime surface | **Artifact**: inspect the delivered artifacts against each criterion; state why browser mode does not apply |

Do not skip Browser mode when a UI path exists.

## 3. Browser walkthrough (Chrome DevTools MCP)

1. Confirm the target URL (local dev server, preview, or documented base URL). Start the app only when the repo docs say how and it is required for the criteria.
2. For each step: navigate or interact, then capture evidence with an accessibility snapshot and a screenshot when the visual result matters. Before saving, inspect the active screenshot tool's schema for its path parameter (for example, `filePath` or `filename`) and the documented configured workspace roots and path semantics. Do not assume the shell worktree is an allowed root.
   - If the worktree is an allowed root, use the schema's path parameter to save each visually relevant screenshot under ignored `.tools/qa-evidence/` (for example, `issue-82/01-before.png`), creating the destination directory if needed.
   - If it is not an allowed root, use a documented, explicitly authorized configuration that permits it, or a supported and explicitly authorized transfer from an allowed shared root into `.tools/qa-evidence/`, if available. Never silently broaden permissions or use path traversal, symlinks, or an unapproved transfer to bypass restrictions.
   - When no authorized MCP capture or transfer route reaches the worktree, a local-shell fallback is available if local browser automation is permitted and `agent-browser` with Chrome is installed. It is a separate browser session and does not inherit the user's authenticated browser; navigate to the confirmed target URL and reproduce the relevant state there. If authentication or another required state cannot be reproduced, report a blocker rather than implying the session is authenticated.

     In PowerShell, create the ignored destination directory, open the target in that local session, then save directly to the worktree:

     ```powershell
     New-Item -ItemType Directory -Force .tools\qa-evidence\issue-82 | Out-Null
     agent-browser open "<confirmed-target-url>"
     agent-browser screenshot --full .tools\qa-evidence\issue-82\01-before.png
     ```

     Replace the URL with the target confirmed for the walkthrough. This route was smoke-tested in this worktree with `agent-browser` 0.45.0 and Chrome; the resulting PNG was shell-readable. That verifies local capture only, not app authentication or a GitHub upload. If the CLI is not installed and installation is allowed, install the official npm CLI with `npm install --global agent-browser`, then install its browser with `agent-browser install`. On Windows, if the user-local npm command is not on `PATH`, prefix both invocations with `& "$env:APPDATA\npm\agent-browser.cmd"` instead of changing permissions or the system `PATH`. This local-shell operation writes the image directly to the worktree; it does not broaden MCP roots or transfer a file across an MCP boundary.
   - Verify the exact destination is a shell-readable image before recording it for PR upload. If neither an authorized MCP route nor a permitted local-shell browser route can produce a readable file, stop screenshot capture and report a blocker with expected versus actual; do not claim a saved file.
3. Use CDP (`Runtime.evaluate`, DOM queries, Network/console) when the criterion depends on runtime state, errors, or responses not visible in the snapshot.
4. On failure: stop the happy path, record the step, expected vs actual, and evidence. Fix is out of scope for this skill unless the user (or `issue-sdlc`) asks to return to Coding.
5. Unlock/close the browser session when finished with all browser work for the turn.

Avoid click-retry loops without new evidence. After four failed attempts on the same step, mark the criterion failed and continue only if remaining criteria are independent.

Keep the screenshot files local and out of the committed change. In the QA evidence table, record each screenshot's workspace-relative path next to the criterion it proves; do not report an ephemeral screenshot artifact as a local file.

## 4. Repository checks

After the walkthrough (or as the sole path in Artifact mode), run the checks described in [`docs/agents/testing.md`](../../../docs/agents/testing.md) and [`docs/agents/commands.md`](../../../docs/agents/commands.md) that apply to the changed workspaces. Record command, exit code, and relevant output.

## 5. Report

Use this template:

```markdown
## QA walkthrough

**Issue:** #<number>
**Mode:** Browser | Request | Artifact
**Result:** pass | fail

| # | Criterion | Result | Evidence |
| --- | --- | --- | --- |
| 1 | … | pass/fail | screenshot path, snapshot note, command output, or artifact path |

### Blockers
- None, or list failed criteria with expected vs actual.

### Repo checks
- `<command>` → exit <code>
```

Gate: every in-scope acceptance criterion is `pass`, and required repo checks succeeded (or have an explicit unavailable reason with manual evidence).
