---
name: web-forms-and-recovery
description: "Design or review Web form labels, hints, input behavior, validation timing, accessible errors, draft preservation, duplicate-submission protection, and irreversible-action safeguards; use when specifying or auditing forms and recovery paths in browser interfaces."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Web forms and recovery

Source markers `[S#]` resolve in `web-review-and-handoff`.

## Labels, hints, and inputs

- Give every field a visible, persistent label. A placeholder is only a format example and never replaces the label. [S4][S6]
- Associate the label with `label` / `for` or an equivalent accessible name, and connect help text and error text through `aria-describedby`. [S4][S6]
- Choose appropriate input types and `autocomplete`, and prefer native controls. [S4]
- A custom control must preserve keyboard operation, accessible name, state, and value.
- Use `fieldset` and `legend` only for a genuinely related group of radio buttons or checkboxes. [S4]
- Put required/optional status, format, unit, and range before the user types.
- Do not rely on a red asterisk alone: expose required status both visually and programmatically.
- Restrict entry only when there is a real need.
- Tolerant input is WAI tutorial advice [S5], not a WCAG requirement: accept reasonable separators and formatting in phone numbers, card numbers, and similar values, then normalize before submission; do not reject values on arbitrary grounds.
- Allow paste, password managers, and autofill.
- Do not use memory questions, non-pasteable verification, or a puzzle as the only authentication method.
- After an error or permission failure, do not clear already-entered content without notice, apart from sensitive fields.

## Validation timing and error presentation

- While a user is typing, do not repeatedly report that a field is "not complete yet".
- Format constraints may be flagged on blur; cross-field and business rules belong at submission or on the server. [S5]
- Client-side validation is a usability improvement, not a replacement for required server-side validation. [S5]
- On a failed submission, show both an error summary at the top of the page or form and an inline error next to each affected field. [S6]
- The summary includes the number of errors, each field's label, the specific reason, what to change, and an in-page link to that field.
- Make the summary heading immediately available to screen readers. [S6]
- Move focus to the error summary (dynamic forms may focus the summary heading) or to the first invalid field, so keyboard users can correct it immediately.
- Mark each invalid field programmatically and associate its error text through `aria-describedby`. Never use a red border as the only error signal.
- Error copy states which field or action failed, why when known and safe to say, what to do next, and a format example where relevant. [S5; WCAG SC 3.3.1]
- Do not blame the user or expose stack traces, credentials, or sensitive identifiers.
- An error summary must be skippable with Escape or another ordinary key and must not become a keyboard trap.
- Successful validation or correction may receive light inline feedback, but do not interrupt screen readers for each successful field.
- Keep live regions restrained so consecutive announcements do not overwrite what the user is entering. [S6]

## Saving, duplicate submission, and irreversible actions

- Preserve completed input and drafts when validation fails, the network fails, the user changes steps, or the session expires and the user signs in again, whenever it is safe to do so.
- Warn before leaving a dirty form or autosave it. Offer explicit "Save draft", "Discard changes", and a way to recover.
- A multi-step flow states the total number of steps and the current position, and allows returning without losing data.
- Do not ask again for information already supplied in the same flow. If information must be reused, populate it automatically or let the user choose to reuse it. [S10; WCAG SC 3.3.7]
- Display an in-progress state immediately after the first submit click and block duplicate submission.
- Idempotency, retry, and result reconciliation follow `async-state-and-retries`.
- When the outcome is unknown, retain the input and let the user look up a receipt; do not immediately submit the same form again.
- Prefer undo for reversible actions.
- Before an irreversible action, a payment, or an action involving legal commitments or important data, explain the consequences and scope and let the user review them. [S5; WCAG SC 3.3.4]
- Confirmation for an irreversible action names the object and quantity, and its default focus must not sit on the destructive button.
- A confirmation dialog never substitutes for undo and good error prevention. [S5]
- This skill owns visible error wording and control flow, not logging. Diagnostic log format and associated-identifier implementation belong to `error-handling-and-diagnostics`; keep secrets, stack traces, and internal paths out of user-visible messages.

## Related skills

- `web-task-flows-and-states` is the Web family entry for task flows and page states; `web-review-and-handoff` owns the `[S#]` source table and review route.
- `web-keyboard-focus-and-dialogs` covers error-summary focus, dialog behavior, and notifications; `web-accessibility-and-themes` covers accessible names, descriptions, and live-region constraints.
- `web-permissions-and-trust` covers permission-denial and session-expiry recovery; `async-state-and-retries` owns retry, idempotency, and result reconciliation; `error-handling-and-diagnostics` owns diagnostic logging and correlation-identifier implementation.
