---
name: app-review-and-handoff
description: "Review app experiences and prepare one-page design handoffs with an anti-pattern fix guide, P0, P1, and P2 severity triage, content, state, accessibility, privacy and platform checklists, three release questions, and an evidence template."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# App review and handoff

Use this fragment for design critique, readiness review, and handoff of native App or mini-program work. It synthesizes team review practice. For detailed rules behind a checklist item, use the matching fragment: `app-experience-foundations`, `app-layout-and-touch`, `app-visual-roles-and-icons`, `app-forms-and-validation`, `app-feedback-and-states`, `app-privacy-and-accessibility`, `app-platform-adaptation`, `interaction-motion`, and `gesture-haptics-and-sound`. Full PC Web and H5 evaluations belong to the relevant `web-*` skills, especially `web-review-and-handoff` and `web-accessibility-and-themes`.

The anti-patterns, review sequence, severity levels, checklist, release questions, and handoff template below are **team baseline**, not platform certification. Official platform thresholds and behaviors are owned by the cited platform guidance; the checks here confirm that those requirements were considered.

## 1. Common anti-patterns and better choices

| Anti-pattern | Why it fails | Better practice |
|---|---|---|
| Login, permissions, rating, and subscription prompts at launch | Users have not seen the value; refusal is high and disrespectful. | Let users try the core first; request at the moment a feature triggers the need; make rating and subscription prompts dismissible and well timed. |
| A five-slide onboarding presentation | It teaches basic OS operation; users skip or forget it. | Offer dismissible contextual tips in the real task, and keep only necessary setup. |
| Full-screen loading blocks every action | A local wait becomes a global block. | Use content skeletons or local progress; keep background work operable; let long tasks be cancelled. |
| Reporting an error only through a toast that vanishes in seconds | Users miss it, cannot recover, and screen-reader users miss it entirely. | Show a persistent inline error with a repair action; reserve toasts for non-critical success. |
| Disabling a button without explanation | Users cannot tell what is missing or how to proceed. | State the missing items, or allow the tap and focus the erroneous fields; keep the input editable. |
| Validation only turns the field red | Color-blind and low-contrast users may not notice, and nobody learns what is wrong. | Combine an icon, text, field focus, and a correction example. |
| Confirming every deletion | Confirmation fatigue leads to blind tapping, and there is still no undo. | Give reversible actions an Undo; use strong confirmation with explicit consequences only for irreversible actions. |
| Using color alone for state or required fields | Color-vision differences, grayscale, and bright light defeat it. | Add an icon, label, asterisk, or shape; test in grayscale. |
| Custom full-screen gestures or custom edge-swipe back | They conflict with system back and cause accidental navigation. | Use system gestures and components; custom gestures are only optional accelerators. |
| Enlarging a phone layout onto a tablet or foldable | It produces whitespace, stretched controls, unreachable buttons, and wasted space. | Use window size classes, upgrade pane count, navigation, and presentation, and preserve context. |
| Ignoring keyboard occlusion and dismissal | Users cannot see the field or put the keyboard away. | Scroll or move the current field above the keyboard; make Next/Done semantics and a visible dismissal path available. |
| Designing only the "data loaded" screen | Real products spend much of their time loading, empty, errored, or offline. | Make the state matrix a design deliverable and spec every state. |
| Showing only blank space when search has no results | Users assume the feature is broken. | Show the query, spelling suggestions, and actions to clear filters or change terms. |
| Flashy motion that cannot be turned off | It causes vestibular discomfort and can obstruct tasks. | Respect Reduce Motion; motion must not block, must be interruptible, and must be disableable. |
| Dark mode as simple color inversion | It breaks brand colors, images, materials, and state contrast. | Use semantic color and material roles; test the real switch; support assistive contrast settings. |
| Notifications and red badges as growth tools | They create fatigue, erode trust, and make users revoke permission. | Notify only when relevant to the user's interest, tier notifications, give control, and define when badges clear. |
| Xiaohongshu-style clickbait or misleading copy | It deceives users, damages trust, and may violate policy. | Describe the actual result and cost; confirmation buttons state the action directly. |
| Excessive glass or transparency over body copy | It reduces readability and makes performance and style inconsistent. | Use material levels as the platform intends; place text on a solid or sufficiently contrasting layer; test Reduce Transparency. |

## 2. Review process: task before pixels

1. In **one sentence**, restate the target users, scenario, main task, and success criterion.
2. Do not read from the visual mockup while someone walks through the novice main path on the prototype. Record every hesitation, scroll, back action, and input.
3. Inject exceptional conditions: slow network, network loss, empty data, very long text, largest font, denied permission, rotation across screens, return from background, and repeated taps.
4. Test on at least one additional device with a different size — for example, a small phone plus a tablet, foldable, or large window. When possible, use real devices and real users.
5. Record each finding as **P0** (release-blocking), **P1** (clear experience problem), or **P2** (improvement opportunity). Each entry includes its location, evidence, recommendation, and owner. Design comps, copy, and prototype states all count as deliverables.
6. **Close the loop after repair.** Once the user accepts the changes, save a failing baseline before editing and fix finding IDs, following `testing-strategy` and `ui-evidence-and-recheck`. After editing, recheck on the same device/viewport and under the same theme, font, permission, and data state. Keep before/after evidence and list items not rechecked or still failing separately. Only findings the user accepts into this round's scope become the delivery contract. If a P0 blocks an accepted goal, fix it first or escalate for a decision. Record the disposition or deferral reason for P1/P2, and never expand scope unilaterally.

## 3. P0 veto checks: fix any failure first

- [ ] The core task can start, continue, finish, and show its result without confusion.
- [ ] System back and close are available; users are not trapped in a page, a loop, or an empty navigation stack; unsaved content is not lost without a prompt.
- [ ] Key and destructive actions are clearly distinct; irreversible deletion, payment, or publishing has confirmation or an undo/failure-recovery strategy.
- [ ] Every interactive control has an accessible name, an adequate hit area, and visible focus/pressed state; a screen reader can complete core paths.
- [ ] At the maximum assistive font size, critical paths are not truncated, overlapping, or hidden by the keyboard; content is scrollable/zoomable.
- [ ] Permissions are requested in context and denial is not a dead end; system dialogs are never forged; users are never forced to accept tracking in exchange for features.
- [ ] Text contrast against key backgrounds is sufficient, and information is not conveyed only by color.
- [ ] Pages remain usable in real light and dark modes, with system large fonts and with Reduce Motion and Reduce Transparency enabled.

## 4. Information architecture and navigation

- [ ] Primary entry positions and counts follow platform convention. Tabs are peer navigation, not actions; available tabs do not disappear without reason.
- [ ] The relationship among title, back/close, and done/cancel is clear. Modals do not nest, and every sheet has a clear exit.
- [ ] Search, notifications, widgets, and deep links lead to sensible destinations and support back; cold start or sign-in restores the original target.
- [ ] Wide-screen, tablet, and foldable layouts are not enlarged phones; state stays continuous across unfolding and folding.
- [ ] Current selection, filters, and scroll position are preserved on return.

## 5. Content, forms, and input

- [ ] Each screen has one primary focus; button labels use concrete verbs; errors state the cause and next step.
- [ ] Pickers, system input capabilities, and prefills reduce typing wherever possible; unnecessary fields have been removed.
- [ ] Labels stay visible and placeholders only hint. The keyboard type is correct, fields are not covered by the keyboard, and there is a way to dismiss it.
- [ ] Validation timing is sensible — do not report an incomplete field while the user is still typing. Errors appear near their field with a clear correction, and input is preserved.
- [ ] Passwords and sensitive fields are secure and passwords are not prefilled. Login flows do not mislead, and denied authorization can fall back gracefully.
- [ ] Empty, loading, error, offline, partial-success, success, and permission-denied states are designed with clear copy and actions.

## 6. Feedback, states, and motion

- [ ] Press, toggle, and submit produce immediate feedback; important states are not conveyed only by sound, color, or animation.
- [ ] Loading shows truthful progress or a skeleton; long tasks support cancellation and return-from-background state; duplicate submission is prevented. Hand API retry, backoff, and idempotency rules to `async-state-and-retries`.
- [ ] Lightweight feedback does not interrupt unnecessarily; alerts appear only when needed, with a sensible number of buttons and appropriate labels.
- [ ] Reversible actions provide undo; the undo label and resulting state are clear; toasts never carry critical errors.
- [ ] Custom gestures have hints, alternatives, and cancellation; they do not conflict with system gestures. Motion is purposeful, interruptible, and respects Reduce Motion — see `gesture-haptics-and-sound` and `interaction-motion`.

## 7. Accessibility, privacy, and visual semantics

- [ ] Execute every row of the accessibility acceptance matrix in `app-privacy-and-accessibility`: spot-check the screen reader, maximum font size, high contrast, reduced motion/transparency, and an external keyboard.
- [ ] All interactive elements have names; dynamic changes and errors are announced appropriately; focus is controlled when a modal opens and closes.
- [ ] The privacy and permission matrix is complete; capabilities are used for real value; denial has an alternative; there is no deceptive pre-permission design and no inducement to enable tracking.
- [ ] Text hierarchy, semantic color, and brand expression are consistent; icons share one style; the App icon matches the interface language; trademarks, fonts, and images are properly licensed.
- [ ] Visual semantics are implemented. If a consumer brand project uses the relevant `toc-*` light visual guidance, it supplies viable dark, high-contrast, and reduced-transparency values through the fallback in `app-visual-roles-and-icons` or through the existing design system. The `toc-*` guidance is not the only color source, and simple inversion is not an acceptable substitute. Interaction, states, accessibility, and platform behavior have not been left out of review.

## 8. Cross-platform acceptance

- [ ] **iOS:** Tab/Toolbar/Sheet/Alert hierarchy and back behavior follow HIG; 44pt targets, Dynamic Type, safe areas, gestures, and materials are checked against the current OS.
- [ ] **iPadOS:** multitasking and window sizes, Sidebar/Split View, keyboard and pointer or Pencil input work, with no evidence of an enlarged phone layout.
- [ ] **Android:** 48dp targets, edge-to-edge insets, window size classes and adaptive navigation, system/predictive back, Material state layers, and font scaling.
- [ ] **HarmonyOS:** system back, recommended 48vp hit areas, cutout/multi-device/adaptive behavior, system transitions and font scaling, and contrast thresholds.
- [ ] **One UI and HyperOS:** large-screen and foldable continuity, applicable 24dp margins and hinge avoidance, Flex mode and hover zones, and HyperOS large-screen tiers and widget requirements.
- [ ] **WeChat mini-program:** capsule avoidance, native navigation/tab hierarchy, splash/loading/toast/error rules, and the host capability boundary.

Use `app-platform-adaptation` for the full per-platform requirements and exceptions.

## 9. Three quick release questions

1. **Can users finish without guessing?** Does the key path have obvious entries, one primary action, and no dead end caused by permissions, data, or back navigation?
2. **Can they recover after something goes wrong?** Is input preserved, can errors be corrected, can failures be retried, can mistakes be undone, and does back restore position?
3. **Can different people and devices use it?** Have you tried a small screen, a large screen, a foldable, maximum font size, a screen reader, one-handed use, dark mode, reduced motion, and denied permissions?

## 10. One-page handoff template

Copy this into the design specification or handoff document.

| Module | Required content |
|---|---|
| Goal and scope | Users, scenarios, tasks, success metrics, target platforms, and minimum OS versions. |
| IA and navigation | Primary entries, hierarchy diagram, deep-link/notification/widget entry points, back rules, and search strategy. |
| Key flows | Main path plus failure, cancellation, permission-denied, and offline branches; entry and exit points. |
| Page state matrix | For each page: initial, loading, empty, error, offline, partial success, success, and permission states; content and CTA for each. |
| Adaptive behavior | Layout, navigation, and content changes for compact/medium/expanded, folded and unfolded inner/outer screens, portrait/landscape, and split screen. |
| Input and validation | Field sources, keyboard type, defaults, validation timing, error copy, and save/recovery behavior. |
| Privacy and permissions | Permission matrix, request timing and explanation, denial fallback, data retention/deletion, and purpose statements. |
| Accessibility | Screen-reader order, names, and states; large text, contrast, and reduced motion; keyboard and one-handed use; acceptance evidence. |
| Platform differences | Differences for iOS/iPadOS, Android, HarmonyOS, manufacturers, and mini-programs, with the rationale for each. |
| Visual direction and token ownership | Source of the light brand visual direction (relevant `toc-*` guidance or owned brand); native App control sizes and platform semantics; dark, high-contrast, and reduced-transparency values from `app-visual-roles-and-icons` or an existing design system. For the token owner, machine-readable export, and pending-export status, follow [Visual role and token handoff](../../../../README.md#visual-role-and-token-handoff). Implementers must not invent unresolved values. |
| Evidence | Test devices and OS/browser versions; viewport/zoom; theme and font settings; data and permission states; issue severity; before baseline and after evidence; unverified assumptions. |

This fragment is design guidance. It does not replace platform review policies, legal advice, or testing with real users. Third-party resources retain their own licenses; Apache 2.0 for any copied Material Symbols examples does not relicense the original guidance in this library.

## Related skills

- **Entry and App rules:** `app-experience-foundations` is the entry for scope, priorities, IA, navigation, and flows. For the rules behind review items, use `app-layout-and-touch`, `app-visual-roles-and-icons`, `app-forms-and-validation`, `app-feedback-and-states`, `app-privacy-and-accessibility`, and `app-platform-adaptation`.
- **Review, evidence, and source routing:** `app-review-and-handoff` is this owner and routes design claims to the listed official sources. Use `testing-strategy` and `ui-evidence-and-recheck` for test design, baseline capture, and recheck evidence; `delivery-and-review-workflow` coordinates accepted scope, findings, and uncommitted changes.
- **Cross-family:** `interaction-motion` and `gesture-haptics-and-sound` own motion, gestures, haptics, and sound; `async-state-and-retries` owns retry and task lifecycle; `web-review-and-handoff`, `web-accessibility-and-themes`, and `web-task-flows-and-states` cover browser H5 review and behavior. Use `code-change-practices` for implementation.

## Sources and provenance

Official platform guidance consulted for the **2026-12-18 (Asia/Shanghai)** baseline, and mapped to the platform checks above:

- Apple HIG: [Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados), [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts), [Modality](https://developer.apple.com/design/human-interface-guidelines/modality), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy).
- Google: [Accessibility — Designing](https://m3.material.io/foundations/designing/structure); Android: [Support different display sizes](https://developer.android.com/develop/adaptive-apps/guides/support-different-display-sizes), [App orientation, aspect ratio, and resizability](https://developer.android.com/develop/ui/compose/layouts/adaptive/app-orientation-aspect-ratio-resizability), [Accessibility foundations](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility).
- Huawei: [General app UX experience standard V31, updated 2026-10-28](https://developer.huawei.com/consumer/cn/doc/design-guides/ux-guidelines-general-0000001760708152); Xiaomi: [Large-screen app UX experience standard, updated 2025-07-31](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2040); Tencent: [WeChat Mini Program Design Guide, updated 2026-04-20](https://developers.weixin.qq.com/miniprogram/design/?lang=en).
- Samsung: [One UI Design Guidelines](https://developer.samsung.com/one-ui), [Designing for foldables](https://developer.samsung.com/one-ui/largescreen-and-foldable/designing_for_foldable.html); Xiaomi: [HyperOS widget design standard, updated 2025-03-28](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1664).

The anti-pattern table, review procedure, severity scale, checklists, release questions, and handoff template are team baseline. Platform names and thresholds belong to their respective owners.
