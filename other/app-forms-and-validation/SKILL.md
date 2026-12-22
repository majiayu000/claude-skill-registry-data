---
name: app-forms-and-validation
description: "Write clear app content and design data entry, selection controls, keyboards, validation, error handling, and recovery so users enter less, understand mistakes, and never lose their input; use when creating or reviewing mobile forms and UI copy."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# App forms and validation

Use this fragment for UI language, form design, input methods, validation, and recovery. Pair it with `app-feedback-and-states` for what happens after submission and with `app-privacy-and-accessibility` for sensitive data and accessible names. Technical retry policy, idempotency, and duplicate-request suppression belong to `async-state-and-retries`; the user-facing rules below still apply.

## Language and UI copy

- Start from **what the user wants to do**, not internal organizational terms. A title explains the current content; buttons use outcome verbs such as "Save changes," "Delete draft," and "Resend," not context-dependent words such as "Confirm" or "Submit."
- **Lead with what matters.** Give each screen one main point. State the result or next step before details. Use short sentences, active voice, direct address, and consistent terms. Avoid unnecessary abbreviations, jargon, and culture-specific jokes that cannot be localized.
- Format numbers, dates, amounts, addresses, phone numbers, and units by locale. Provide sensible defaults and examples so users never have to guess the format.
- **Error copy has three parts:** what happened, why (when known), and what the user can do. Example: "Couldn't upload the photo because the network disconnected. Check your connection and try again." Do not say "Error 503," blame the user, or provide only a code.
- Success messages need not interrupt. Use more prominent feedback only when the user might miss the result, such as after asynchronous work, a background operation, or a complex navigation jump.
- **Plan for localization expansion** in English, Chinese, and other languages. Buttons, labels, titles, and toasts can grow substantially after translation. Design for long strings or allow wrapping. Source-code edits to non-ASCII copy must follow `text-encoding-safety`.
- **Make text independently understandable.** Image alternative text, icon-control labels, errors, and status messages must not say "Tap here" or "Image 1." Action names include their object, such as "Delete 3 expired files." Follow `app-privacy-and-accessibility` for how these names are exposed to assistive technology.

## Forms and data input

| Rule | Practice | Why |
|---|---|---|
| Ask only when necessary | Collect only information needed for the current task. Defer nonessential fields or make them optional. | Reduces abandonment, privacy risk, and input burden. |
| Prefer choosing to typing | Use pickers, segmented controls, radio buttons, checkboxes, or menus when options are limited and enumerable. Use a date picker for dates. | Reduces spelling errors and keyboard effort. |
| Prefill when possible | When suggesting data from the system, account, location, camera/OCR, or clipboard, explain first and respect permissions; keep suggestions editable. | Saves effort while improving accuracy. |
| Let users act before interrupting | Keep a form to one page when its fields fit on one screen. Split very long flows into logical steps with progress, a way back, and draft saving or autosave. | Avoids overwhelming users with the whole task at once. |
| Keep labels persistently visible | The label remains visible after entry. A placeholder only gives an example or format hint; it never replaces the label. | Users do not forget what a filled field means. |
| Match the keyboard | Use the appropriate keyboard for email, numbers, phone, URL, and multiline text. Use a secure field for passwords and never prefill a password. | Fewer keyboard switches; lower disclosure risk. |
| Preserve logical order | Focus and switch order follows visual order. Auto-focus at most the first field that needs input per screen, and only when helpful. | Keyboard and screen-reader users proceed in a predictable sequence. |
| Choose safe defaults | Defaults are safe, common, and reversible. Do not preselect dangerous actions. | Prevents accidental harm. |
| Protect entered data | Warn before leaving unsaved work, keep values after errors, and allow retry after a network failure. | Repeating work is one of the most frustrating experiences. |
| Handle sensitive data carefully | Keep passwords in secure fields, never prefill them, prefer passkeys/system credentials and multi-factor authentication, and never put secrets in URLs or visible text. | Reduces credential and personal-data leakage. |

- **Mobile input principles:** Apple HIG advises obtaining information from the system when possible, helping while users fill a field, describing requirements clearly, validating before final submission rather than only at the end, avoiding forced typing when a choice exists, and supporting paste and drag-and-drop. WeChat likewise emphasizes reducing input and using camera/OCR/location capabilities after users understand and authorize them.
- **Keyboard behavior:** the page must not let the keyboard cover the active field. Provide an obvious usable dismiss action such as Done/Return or scrolling to dismiss; do not force users to hit a tiny keyboard-close icon. With multiple fields, use semantic Next/Done actions and submit only at the final step. Before a single-line Return submits, ensure it cannot cause an accidental submission.
- **Show and hide passwords:** offer this only when it does not weaken security. After a credential error, retain the account name but not the password. When a session expires, explain it at the point of the current operation rather than abruptly wiping the flow. Prefer passkeys and other passwordless sign-in, with an alternative for cross-device access and situations where the primary method is unavailable.

### Selection and input controls

| Control | Correct use | Boundary and feedback |
|---|---|---|
| **Switch / Toggle** | A binary setting that takes effect immediately. | No separate Save. Adjacent text explains what the state means; never label it only "On/Off." |
| **Checkbox** | Independent options that allow multiple selections, including none. | Use for independent choices, not mutually exclusive ones. |
| **Radio button** | Mutually exclusive options, usually with a clear default. | Do not use a radio list for scrolling through very many options. |
| **Segmented control / Tabs** | A small number of peer, mutually exclusive views. | It switches views, not submits a form. Apple tabs switch peer content views; Android tabs sit under the app bar. |
| **Picker / date-time picker** | Longer lists; predictable option order, with search or grouping when needed. | Use a system date picker or explicit year/month/day fields, not an ordinary text box for a date. Keep the selection in context in a sheet or popover instead of a full-page jump. Coarse durations may use sensible intervals. |
| **Stepper / Slider** | Stepper for precise small-range increments; slider for a continuous quantity. | A slider shows its current value. Never use a slider to choose a few precise discrete items. |

## Validation, errors, and recovery

- **Choose validation timing deliberately.** Do not report "not finished yet" errors while a user is still typing. Format constraints such as numeric input, date rules, and length limits may give immediate feedback. Email or username checks may run on blur. Final validation may occur on submission. Apple recommends dynamic validation rather than waiting until the end to disclose every problem.
- **Put errors beside their fields.** Mark which field is wrong and explain how to fix it. When several errors exist, also summarize them at the top or bottom of the page and provide links or scrolling to the first problem. Never only turn the field red.
- **Preserve input** on validation failure, network failure, backgrounding, and retry. A recoverable draft is better than starting over.
- **Do not lose entered work mid-task.** Save state across pull-to-refresh, rotation, and advancing to the next step. Use confirmation only for genuinely dangerous or irreversible operations.
- **Make retries safe and understandable.** Explain what retry will do and whether it can submit twice. Long operations should be cancellable. If submission succeeded but the confirmation response timed out or the network dropped, rely on an idempotent result or receipt instead of tempting the user to pay or send again. This is a general design risk, independent of a specific API.
- **Respond differently by recovery class.** Do not label every action "Retry."

| Recovery class | Examples | Appropriate response |
|---|---|---|
| **Retryable** | Network interruption, timeout | Explain the interruption; offer retry where repeating is safe. |
| **Editable** | Format or field error | Preserve input, identify the issue, and guide correction. |
| **Needs an alternative** | Permission denied, device or capability unsupported | Offer another path, explain the limitation, and avoid a dead-end retry. |
| **Needs support** | Unknown service error | Give a support or feedback route and enough non-sensitive context to report it. |

## Related skills

- **App entry and review:** `app-experience-foundations` is the entry for scope and flows; `app-review-and-handoff` covers review, evidence, and source routing.
- **App neighbors:** `app-feedback-and-states` owns post-submission states and feedback; `app-privacy-and-accessibility` covers sensitive data and accessible names; `app-layout-and-touch` covers keyboard-safe layout.
- **Cross-family:** `async-state-and-retries` owns retry policy, idempotency, and duplicate-request suppression; `web-forms-and-recovery` covers browser H5 forms. Use `text-encoding-safety` for non-ASCII copy edits and `code-change-practices` for implementation.

## Sources and provenance

Official guidance consulted at the **2026-12-18 (Asia/Shanghai)** baseline:

- Apple HIG: [Writing](https://developer.apple.com/design/human-interface-guidelines/writing), [Inclusion](https://developer.apple.com/design/human-interface-guidelines/inclusion), [Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data), [Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields), [Virtual keyboards](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards), [Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers), [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles), [Sliders](https://developer.apple.com/design/human-interface-guidelines/sliders), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).
- Google: [Material 3 style guide](https://m3.material.io/foundations/content-design/style-guide), [writing and text](https://m3.material.io/foundations/content-design/writing-and-text).
- Tencent: [WeChat Mini Program Design Guide, updated 2026-04-20](https://developers.weixin.qq.com/miniprogram/design/?lang=en).

Named platform behaviors are official guidance from their owners. The copy heuristics, control comparisons, recovery table, and synthesis are team baseline. Platform names are trademarks of their owners.
