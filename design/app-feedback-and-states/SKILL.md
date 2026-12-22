---
name: app-feedback-and-states
description: "Design app feedback and every page state, including loading, skeletons, empty and error views, offline and partial success, undo, notifications, widgets, and discoverability; use when building or reviewing visible interface states and response behavior."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# App feedback and states

This fragment owns the visible response to user actions and the complete state matrix for data-driven pages. For haptics and sound patterns, refer to `gesture-haptics-and-sound`; for the visual motion itself, refer to `interaction-motion`. Keep the state semantics here even when animation or sound is removed. For retry timing and backend task lifecycles, hand off to `async-state-and-retries` as described below.

## Feedback hierarchy: light responses for small actions, interruptions only for big events

| Level | Examples | When it applies |
|---|---|---|
| **Immediate micro-feedback** | Pressed state, focus/hover state, a subtle haptic cue, button state change, progress ring | Every interaction, so the user knows input was received. Material 3 expresses hover, focus, pressed, and dragged with state layers, and specifies no state layer for disabled. Mobile especially needs visible press feedback. For haptic and sound specifics use `gesture-haptics-and-sound`. |
| **Local state** | Button loading, field validation, inline success, an update notice at the top of a list | Feedback stays near where it happened and interrupts as little as possible. |
| **Lightweight, non-blocking** | Snackbar/Toast, undo bar, top banner | Something should be confirmed without blocking. Toasts suit lightweight success, but never carry critical information that disappears after seconds or complex errors. |
| **Modal / blocking** | Alert, full-screen result page, blocking permission dialog | Only for a critical decision, irreversible risk, or something that must be handled before continuing. Apple says alerts are rare and must not be used for startup or common reversible actions. |

## Every data-driven page needs explicit states

List these states for every data-driven page; do not prototype only the "has data" version.

- **Initial / first entry:** show meaningful structure or real content. Do not silently leave a blank screen waiting, and do not delay usable time with a full-screen loading overlay.
- **Loading:** use determinate progress when duration is known and measurable; otherwise use indeterminate progress or skeletons. Show whatever is already usable and allow other non-conflicting actions. Apple says show progress after a brief wait, display content as soon as possible, and avoid inaccurate progress. WeChat advises local loading where possible, cancellation and a progress bar for long waits, and at most one loading animation per screen.
- **Empty:** distinguish "the user has created nothing yet," "filters returned zero results," "completed / all cleared," and "feature not yet available." For the first case offer creation or guidance; for zero results offer clearing filters, renaming, or broadening search. Do not use one illustration for every kind of empty state.
- **Error:** keep local errors local. For whole-page failure, offer retry, offline explanation, or another route. Never disguise no network as empty data. Error explanation and a recovery action outrank an error code.
- **Offline / weak network:** preserve entered content, do not block cached content, mark data that may be stale, and offer a time to retry. Do not loop automatic retries and flood the screen.
- **Partial success / partial failure:** tell the user which items succeeded, which did not, and what happens next. Never use one "Failed" message that erases what already succeeded.
- **Success:** make completion or the result visibly clear. Do not celebrate with a dialog when unnecessary. Make follow-up actions such as view, undo, continue, or back explicit.
- **Permission denied / feature unavailable:** explain what is missing, why it is needed, and how it can be enabled. Denial is not a dead end. Do not use "Open Settings and turn it on" as the only copy; provide a degraded alternative when one exists.
- **Long content and boundaries:** test very long titles; zero, one, or many items; very large amounts; dates spanning years; duplicate submission; and returning to re-enter the page.

## Loading, placeholders, and progress

- **Skeletons should reflect the real layout** and be replaced incrementally. A skeleton that differs considerably from the final structure causes the page to jump. Only decorative animation may be text-free; functional progress needs a readable status message.
- **Determinate versus indeterminate:** download, upload, and installation can show determinate progress. Unknown network duration uses an indeterminate indicator. Never fabricate 99% and then hang.
- **Long tasks:** show status, completed steps, and a way back to the result. Offer cancellation or explain backgrounding, and let users leave and return to see progress. WeChat notes that a mini-program launch page is for branding only and cannot host complex logic. Loading animation should be simple and local rather than global wherever possible.
- **Do not fake a whole-page load.** For very short operations, a lightweight button loading state may suffice. Avoid a full-screen spinner on every switch. Keep available navigation and actions usable.
- **Handoff for asynchronous behavior:** this fragment owns user-visible loading, determinate/indeterminate progress, cancellation, state on return, errors, and prevention of duplicate submission. Request retry/backoff, idempotency boundaries, polling or subscriptions, cache refresh, and task lifecycle belong to `async-state-and-retries`. Do not use decorative animation or client timers to pretend a real task is progressing or finished.

## Empty states, errors, and undo

- An empty state is **an explanation plus a reason in the user's language plus one clear next step**; never just "No data."
- **Undo and redo** are preferable to confirmation dialogs for reversible actions. Apple requires the button or message to state what will be undone, such as "Undo Delete." If the result leaves the current screen, still provide a path to undo. Combine multi-step undo by logical action. Besides system conventions such as shake, the Edit menu, or keyboard shortcuts, also provide a visible undo control where useful.
- **Destructive confirmation** is for irreversible deletion, large transactions, clearing content, and similar high-stakes moments only. Confirm buttons use the specific action such as "Delete" or "Clear." Do not make a dangerous option the highlighted safe default. Do not show a confirmation dialog for every ordinary action.
- **Toast / Snackbar:** only lightweight, noncritical information with brief text. If it carries one optional action, allow enough time to use it. WeChat states that toasts normally disappear after about **1.5 s**, suitable for light success or noncritical notice, not errors; critical errors must remain and be recoverable. Screen-reader users must not miss information offered only by a visual toast. Follow `app-privacy-and-accessibility` for announcements.

## Notifications, system surfaces, and discoverability

- **Notifications require demonstrated user value and authorization before retention.** Do not treat notifications as a marketing channel. Use each system's importance levels with restraint. Apple gives non-communication notifications **Passive, Active, Time Sensitive, and Critical** levels; Critical requires a special entitlement. Choose the lowest interruption level that meets the need and respect Focus/Do Not Disturb. Android likewise requires design by relevance and timeliness, user control, and no abuse of channels to bypass permission.
- **Notification content:** at a glance, show who sent it, what happened, and what can be done. Avoid bait titles or hidden sender/object. Tapping should open the corresponding content, and Back should make sense from there.
- **System surfaces:** widgets, Live Activities, HarmonyOS live windows, lock-screen content, App Shortcuts, and App Clips must be **glanceable, fresh, and action-focused**, not the home page shrunk into a thumbnail. Apple's current HIG covers Live Activities, widgets, and notifications under System experiences and Technologies. Xiaomi's HyperOS widget specification explicitly requires focus on key information and direct action; no text inputs inside widgets, no vertical or horizontal scrolling within them; dark mode and screen-reader support; states for no network, no data, unauthorized, signed out, and empty content. Do not make opening the app the widget's only value.
- **Discoverability:** do not introduce a feature only through a red dot or hidden gesture. On first entry, show a gentle, ignorable hint in the relevant place. Red dots and badges signify genuinely unread or exceptional items needing attention; they are never permanent decoration.

## Related skills

- **App entry and review:** `app-experience-foundations` is the entry for scope and flows; `app-review-and-handoff` covers review, evidence, and source routing.
- **App neighbors:** `app-forms-and-validation` owns entry errors and recovery; `app-privacy-and-accessibility` owns accessible names and announcements.
- **Cross-family:** `gesture-haptics-and-sound` owns haptics and sound; `interaction-motion` owns transitions and motion; `async-state-and-retries` owns retry timing, polling, and task lifecycles; `web-task-flows-and-states` covers browser H5 page states.
- **Implementation:** use `code-change-practices`.

## Sources and provenance

Official guidance consulted at the **2026-12-18 (Asia/Shanghai)** baseline:

- Apple HIG: [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback), [Loading](https://developer.apple.com/design/human-interface-guidelines/loading), [Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators), [Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo), [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts), [Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications), [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), [Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).
- Google: [Material 3 states](https://m3.material.io/foundations/interaction/states/overview).
- Tencent: [WeChat Mini Program Design Guide, updated 2026-04-20](https://developers.weixin.qq.com/miniprogram/design/?lang=en).
- Xiaomi: [HyperOS widget design specification, updated 2025-03-28](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1664).

Platform levels, timing values, and system-surface requirements are official guidance from their owners. The state matrix, feedback hierarchy, and copy checks are a team synthesis. Platform names are trademarks of their owners.
