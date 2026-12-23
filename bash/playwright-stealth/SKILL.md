---
disable-model-invocation: true
name: playwright-stealth
description: Use Playwright CLI on pages that detect CDP or chrome.debugger during startup. Adds debugger-free open and reload, delayed handoff, document_start MAIN-world scripts, early lifecycle/request traces, and all-tab discovery while retaining stock playwright-cli commands after attachment.
allowed-tools: Bash(playwright-stealth:*) Bash(playwright-cli:*) Bash(bun:*)
---

# Playwright Stealth

This skill complements `playwright-cli`. Use it only when debugger presence during
page startup changes or blocks the target. Read the normal Playwright CLI skill
for stock snapshots, interactions, storage, screenshots, and tracing.

This skill's connection workflow overrides the normal skill's mandatory first
HTTP navigation after extension attachment. The bootstrap connect page closes
itself automatically after setup and no control tab remains; the relay is
held in the background. Never treat any extension page as a web target.
Apply `page.emulateMedia({ colorScheme: null })` only after handing off and
selecting the replacement web target, when rendering fidelity matters.

`playwright-stealth` is a thin wrapper. Use it for both stealth and stock commands
within the session so the unpacked extension ID is always supplied.

## Preconditions

```bash
playwright-stealth stealth-help
playwright-cli --help
```

If the first command is missing, stop and ask the user to follow the extension
README installation. Do not silently fall back to ordinary CDP when startup
detection is the issue.

The Chrome profile must have the unpacked extension loaded. Enable **Allow user
scripts** when `--init-script` is needed. Chrome should be started with
`--silent-debugger-extension-api` to suppress its visible debugger banner. That
flag does not conceal debugger attachment from page code.

## Connect

```bash
playwright-stealth -s=stealth attach --extension=chrome
playwright-stealth -s=stealth stealth-state
```

Attachment must report a created session. The bootstrap page closes itself
automatically; stock `tab-list` shows attached targets only. Extension
status remains available from the toolbar action.
Detach rather than close an externally owned browser:

```bash
playwright-stealth -s=stealth detach
```

## Setup

Portable Bun setup from the extension directory (no dependencies to install):

```bash
bun link
playwright-stealth stealth-help
playwright-stealth -s=stealth attach --extension=chrome
playwright-stealth -s=stealth stealth-state
```

The bootstrap page closes itself automatically. After a successful wrapper
attach it is dismissed promptly through the bridge; otherwise (direct stock
CLI use or handshake failure) it falls back to closing itself after 30
seconds. Native `stealth-*` commands
use the background loopback bridge (default port `17329` in `17320..17339`,
override with `PLAYWRIGHT_STEALTH_BRIDGE_PORT`). A port-in-use error means
another command is running; a bridge timeout means the relay is not
connected. Browser or extension restart drops in-memory relays, operations,
and traces.

## Choose the right workflow

### Existing page already initialized

List every Chrome tab without attaching a debugger, then hand over only the
chosen tab:

```bash
playwright-stealth -s=stealth stealth-tabs
playwright-stealth -s=stealth stealth-handoff --tab-id=123
playwright-stealth -s=stealth tab-list
playwright-stealth -s=stealth tab-select 1
```

`stealth-tabs` lists all Chrome tabs. Stock `tab-list` lists only attached
Playwright targets. Never attach all tabs automatically. When no web target
is attached, prefer `stealth-tabs`: a stock page command may create an
attached blank page by stock CLI design, which can be closed normally.

### New detection-sensitive page

Manual readiness is the safest default:

```bash
playwright-stealth -s=stealth stealth-open "https://example.com/"
# Confirm readiness from extension traces or visible browser state.
playwright-stealth -s=stealth stealth-handoff --tab-id=123
playwright-stealth -s=stealth tab-list
```

Use an automatic policy only when its condition is a reliable attachment point:

```bash
playwright-stealth -s=stealth stealth-open "https://example.com/" --ready=complete --settle-ms=1500 --timeout-ms=60000
playwright-stealth -s=stealth stealth-open "https://example.com/" --ready=media --settle-ms=5000 --timeout-ms=90000
playwright-stealth -s=stealth stealth-open "https://example.com/" --ready=selector --selector="main" --timeout-ms=60000
```

If a page resets after attachment, increase settle time or use manual handoff.

### Detection-sensitive reload

The tab must first be attached:

```bash
playwright-stealth -s=stealth stealth-reload --tab-id=123 --ready=manual
playwright-stealth -s=stealth stealth-handoff --tab-id=123
playwright-stealth -s=stealth tab-list
playwright-stealth -s=stealth tab-select 1
```

The Chrome tab ID stays the same. The old Playwright `Page` closes and handoff
creates a replacement target. Reacquire it with `tab-list` and `tab-select`.
Ordinary `reload` keeps the debugger attached and preserves the same Page.

## Early code before site scripts

`--init-script` is plain MAIN-world JavaScript registered before navigation at
`document_start`. It is not Playwright code. It may install event hooks and
return a serializable value or Promise. Keep it under 20,000 characters.

```bash
cat > /tmp/early.js <<'JS'
window.__early = { installedAt: Date.now(), readyState: document.readyState, events: [] };
for (const type of ["DOMContentLoaded", "load", "pageshow"])
  addEventListener(type, () => window.__early.events.push(type), { once: true });
return window.__early;
JS

playwright-stealth -s=stealth stealth-open "http://127.0.0.1:3000/" --ready=complete --init-script=/tmp/early.js
playwright-stealth -s=stealth stealth-trace --operation-id=1
```

Early code runs without Playwright or `chrome.debugger`. Results are buffered
until handoff. The page can observe or modify MAIN-world state, so use it for
inspection and hooks, not as an integrity boundary.

## State, traces, and cleanup

```bash
playwright-stealth -s=stealth stealth-state
playwright-stealth -s=stealth stealth-trace --operation-id=1
playwright-stealth -s=stealth stealth-trace --tab-id=123
playwright-stealth -s=stealth stealth-clear-trace --operation-id=1
playwright-stealth -s=stealth stealth-cancel --operation-id=1
```

Stealth command stdout is one clean JSON document. A nonzero exit is failure.
Early traces contain bounded lifecycle and request metadata, not headers, bodies,
or interception. Cancel abandoned operations. Timeouts leave existing tabs
detached rather than attaching early.

## After handoff

Use normal commands through the wrapper:

```bash
playwright-stealth -s=stealth snapshot
playwright-stealth -s=stealth click e12
playwright-stealth -s=stealth requests
playwright-stealth -s=stealth run-code "async page => ({ title: await page.title() })"
```

Avoid main-world `eval` or `run-code` until needed on fingerprinting-sensitive
pages. The delayed startup prevents early debugger detection; it does not make
later debugger attachment invisible.
