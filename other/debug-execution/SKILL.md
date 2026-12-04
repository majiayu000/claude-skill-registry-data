---
name: debug-execution
description: Choose a non-intrusive execution path for debugging or verification, when GUI, input or execution-route choice matters (headless, background Computer Use, native windows, dialogs/alerts). Not for routine logic debugging or a new verification gate.
---

# Debug Execution

Layer: **Practice**. Preserve the required behavior and the user's working environment.

## Choose the least intrusive equivalent route

1. Prefer CLI/API, targeted tests, traces and headless/offscreen execution when they preserve the behavior being investigated.
2. If actual UI is material, use the real application with target-scoped background observation and semantic actions (Computer Use, accessibility, window capture or supported automation). A live GUI is not headless.
3. If background capability is insufficient, use an existing suitable dedicated display/session or foreground lease only when necessary, equivalent and authorized. Do not create a VM, extra login session, daemon or automation stack by default. Never silently fall back to foreground input.

Protect user focus, pointer, keyboard, clipboard, windows and desktop. Measure foreground/focus before and after the first background probe and consequential actions; on unexpected change stop that route, reconcile user activity and classify intrusive actions as Level 3. Unverified non-interference is not Level 2 proof. Track task-owned PID + start identity (including helpers/watchdog); cancel/reap only owned processes, never pre-existing user instances. Scoped authorization suffices; no routine click requests.

## Observe the whole relevant UI

The target includes main and child windows, popups, menus, sheets, modal dialogs, alerts, startup/crash-recovery UI, file choosers and relevant separately hosted/system UI. Observe actual owner/instance, surface identity, modality, message, actions and state transition; do not assume the main window or accessibility tree is complete.

Register dialog/event observation before triggering a potentially blocking action. Use bounded out-of-process observation and action where a modal blocks the app/main thread. On timeout reconcile surfaces, process and side effects before retry; never treat silence as success or blindly press Enter/Escape. See [GUI surfaces](references/gui-surfaces.md) for recovery and the relevant platform only.

Act only on an identified surface within task authority. A known benign task-owned dialog may be handled autonomously; no blanket accept/dismiss. Never bypass protected authentication, consent, elevation or security UI, or commit destructive/unsaved-data decisions without authority. Preserve evidence and continue independent work if blocked.

## Evidence and boundaries

Verify resulting behavior, dialog disposition and protected user state; record actual route and unmet coverage. A mocked dialog, headless renderer, AX/UIA result or screenshot alone does not prove native GUI interaction. No new full GUI/E2E gate for ordinary tickets.

Optional peer guidance: cause/reproduction -> selected debugging skill; evidence/stage -> [quality-gate](https://github.com/rebuildup/aude-skills/blob/main/skills/quality-gate/SKILL.md); ownership -> [sandbox-runtime](https://github.com/rebuildup/aude-skills/blob/main/skills/sandbox-runtime/SKILL.md); host -> [execution placement](https://github.com/rebuildup/aude-skills/blob/main/organization/execution-placement.md); retry -> [agent-recovery](https://github.com/rebuildup/aude-skills/blob/main/skills/agent-recovery/SKILL.md). Follow applicable canonical guidance via these links, preferring a version-matched installed copy when available; no peer is a mandatory dependency. If unavailable, use project contracts and preserve safety; no invented authority or mandatory vendor/runtime.
