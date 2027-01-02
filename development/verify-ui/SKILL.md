---
name: verify-ui
description: Render and verify a web UI in a real browser, loaded before any browser tool is pointed at the app under test (Chrome DevTools, Claude in Chrome, a site-tools MCP server, Playwright, or a built-in browser), when asked to look at a result, open the browser, take a screenshot, open localhost, check mobile or dark mode, or act on pasted-image feedback.
argument-hint: "[url-or-route] [--port <n>] [--mobile]"
---

## Context

Dev script: !`jq -r '.scripts.dev // "(none)"' package.json 2>/dev/null || echo "(none)"`

Framework marker: !`if find . -maxdepth 1 -name 'next.config.*' -print -quit | grep -q .; then echo "next.config"; elif find . -maxdepth 1 -name 'vite.config.*' -print -quit | grep -q .; then echo "vite.config"; else echo "(unknown)"; fi`

Listening dev ports: !`out=$(lsof -nP -iTCP:3000-3010,5173-5183 -sTCP:LISTEN 2>/dev/null | head -5); echo "${out:-(none)}"`

## Instructions

**The one rule: every visual claim rests on what the browser rendered and you read.** A diff that reads right, a green build, and a 200 response all stop short of pixels. The bar is a report where each claim sits beside the evidence that decides it: open [examples/render-check.md](examples/render-check.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Find the target.** `$ARGUMENTS` holds a route or full URL, `--port <n>`, and `--mobile`. With no arguments, take the target from the conversation; a pasted fragment like `[<div class="..."> in Component (at path/file.tsx:85:6)]` names the exact component and the file to open.

2. **Read who owns visual review** in the repository's standing instructions (`AGENTS.md`, `CLAUDE.md`, project memory) before opening anything.
   - When the user reviews visuals themselves, make only authorized changes, start no browser loop, and hand over.
   - When they require asking before opening a browser, ask once.

3. **Reuse only evidence that still holds.** An earlier observation counts only for the same build (local edits included), route, data, state, viewport, theme, locale, and actions. After parallel work, run the shared journey again on the assembled build.

4. **Reach a running app** by the first of these that exists:
   - A server from the ports probe that serves this app, or a tab already open on it. List the browser tool's tabs before concluding that there is no browser; a missing Playwright install is not a missing browser.
   - The repository's own browser harness (Playwright or Cypress suites, Storybook, an Electron debug launch), which already knows startup, auth, and fixtures.
   - A dev server you start as [Server lifecycle](references/browser-loop.md#server-lifecycle) describes. Take the port from its log, because a framework moves to another port when its default is busy and a hardcoded URL then tests the wrong app.

   When the sandbox refuses the port or the browser calls, or nobody can approve them, follow [Unattended runs](references/browser-loop.md#unattended-runs).

5. **Choose the browser tool** from those this session exposes, searching the tool list when they are deferred. With several, take the one the standing instructions name, else one that can emulate both a viewport and a color scheme. [Browser tools](references/browser-loop.md#browser-tools) lists what each family cannot do.
   - Open the page where the tool opens it by default, which is the person's configured browser. Use a private or isolated target only for a claim about a signed-out state.
   - Use 1440x900, or 390x844 with mobile and touch for `--mobile` or feedback that came as a phone screenshot.

6. **Give the page real data before judging layout**, because an empty local database hides every alignment bug that real rows cause.
   - Seed it from the repository's fixtures, or run against a scratch copy of the product's data, with timestamps shifted to now when the copy is old. Never run against the live store.
   - When a surface needs live data the local run cannot reach, load the new build into the deployed page in the user's signed-in browser, as [Preview on production data](references/browser-loop.md#preview-on-production-data) describes. Browse read only, click nothing that writes, and report it as a preview of unreleased code on production data.

7. **Assert the specific claim on the hydrated page.** Navigation resolves before the app hydrates, so wait 1 to 2 seconds or poll for an app marker inside the same script call that queries the exact node. Then take a screenshot, look at it, and judge it against the ask and against any reference image the user gave. [Assertion traps](references/browser-loop.md#assertion-traps) covers forms, hover, and console errors.
   - Set the viewport emulation in the same message as each measurement or capture, and read the viewport width in the same script call. A navigation, a reload, or a detached tool session can drop the emulation unnoticed.
   - A claim that something is fixed needs both sides under the same URL, viewport, and steps: the broken state from the pre-change code first, then the fixed state.
   - A change to a shared component is asserted on every page that renders it, not only the page the feedback named.
   - A spacing claim is measured between facing border boxes, along the shared leading edge, and from the surface edge to the first child, because a computed gap misses child margins and an intervening wrapper. Compare within and between groups, after wrapping, and in the loading, empty, and error states.

8. **Watch each changed interaction frame by frame** with [the frame probe](references/browser-loop.md#continuous-interaction) or a browser trace, for about 1.5 seconds around real input, and report the worst intermediate frame beside the settled one.

   | Transition | Requirement |
   |---|---|
   | Ordinary switch with usable content | Fails on blank content, a placeholder, a height change, or a jumping selection mark, even for one frame |
   | First load | A delayed placeholder is fine when it fits the content that replaces it |
   | Change of identity or access | Shows a neutral frame or the newly authorized content immediately. Fails on any remnant of the old private result, even a hidden one that stays accessible or interactive, on a late reply that replaces current data, and on an action bound to the wrong record |
   | Pointer or continuous input | Holds through rapid reversal, a drag across the boundary and back before release, interruption, scroll under load, and closing after a dwell |

   For a change of identity or access, track a marker for the old result, the new heading, and the enabled actions in the same frames. Visibility shows neither what assistive technology can still reach nor which record an action targets, so check the accessibility tree, and the action on a safe test fixture, separately.

9. **Run the detail audit** on real data and again after each action, with the second snippet `preview.mjs` prints or the contents of `<this skill's directory>/scripts/detail-audit.js`. Resolve each finding, or name it with the reason for accepting it.

10. **Check the locales** when the product ships more than one and the change touches text, layout, or the locale itself. [Locales](references/browser-loop.md#locales) has the method.
    - Switch language through the product's own control on a page that holds a draft, a selection, and an open overlay. Fail lost work and any frame that mixes languages or pairs new text with the old direction, in the page title, accessible names, and open overlays too.
    - Switch twice quickly, where the last choice must win over a late first catalog. Then reload and inspect the first paint.
    - In the pseudo locale, text without brackets bypassed the catalog unless it is data, a brand, or a code. A missing closing bracket means the end is cut off, even when the detail audit is clean.
    - Compare a locale's capture only with that locale's own earlier capture, under the same viewport, data, clock, time zone, and loaded fonts. Without one, a regression claim is unproven. Never replace a baseline to make a comparison pass.

11. **List the states the change touches**: each viewport the surface supports, light and dark, empty, loading, error, and each flag or permission that changes the surface. Check each one or mark it not checked with the reason, because one screenshot of one state never closes a run.

12. **Fix only when the request authorized fixing.** After the edit, reload the page once hot reload has run, because a hot update can keep serving the old module, then assert and capture again. When the request asked only to look, or a read-only caller composes this skill, apply no edit: hand back the finding with its cause at the exact `file:line`, and label any suggested change as not applied.

13. **Tear down.** Close the tabs this run opened, return a tab it reused to its page and state (reload one that held a production preview), and kill only the recorded PID of a server this run started, never a process by name. Then `lsof -nP -iTCP:<port> -sTCP:LISTEN` prints nothing.

14. **Report** the build identity, the browser tool, the URL with its real port, the viewport, the expected and measured result of each claim with its capture, and each state or path not checked.

### Rules

- Never add Playwright or another browser dependency to the project for this verification.
- Never inject DOM or app state to produce the state under test; drive the UI the way a user would, and use state inspection only to confirm what was observed. A script that dispatches a wheel, drag, or key event is injection too, so report a gesture the browser tool cannot perform as not checked. The preview in step 6 is the one exception.
- In a workspace showing personal or customer data, do not save screenshots or snapshots without the user's agreement.
