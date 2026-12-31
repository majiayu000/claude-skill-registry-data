---
name: carbon-content-design
description: "Use when writing or reviewing interface copy for an IBM Carbon or IBM Design Language product, covering sentence-style capitalization, action labels, label and helper wording, notification error-message structure, empty states, and table copy in line with IBM Style and accessibility content guidance."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon Content Design (IBM)

This skill applies the official Carbon content guidance and component copy rules read on 2026-12-23. It is original guidance for this library, not an IBM publication. It owns IBM/Carbon-specific interface wording choices: capitalization, product terminology, action labels, notification and empty-state copy, and table labels. General Web form-validation wording and recovery flow remain with `web-forms-and-recovery`. The product's locale team owns localized copy; Chinese or other non-English wording should follow that locale's IBM guidance rather than being translated word for word from this file.

## Authority and scope

- **Use only for an IBM/Carbon surface.** Apply this skill when the product or content explicitly follows IBM Design Language or Carbon. `carbon-components-and-patterns` chooses variant and placement; this skill owns Carbon-specific copy for actions, notifications, empty states, and tables. For field validation and recovery, `web-forms-and-recovery` owns the flow and visible field-error wording; apply the Carbon message structures below inside that flow.
- **IBM Style is the first reference.** Carbon directs teams to IBM Style for language, grammar, capitalization, terminology, punctuation, and numbers. When a term, spelling, or punctuation decision is not stated here, use IBM Style and the product glossary instead of inventing a house rule.
- **Accessibility content is part of the voice.** IBM Accessibility's content design guidance covers alternatives for visuals and audio, errors and messages, labels and inputs, and context. Follow it together with `web-accessibility-and-themes`; an error that names the problem but hides the recovery is incomplete.
- **Use the installed product's terminology.** Reuse the nouns the product already uses for its objects and actions. Do not introduce synonyms for the same entity because a sentence sounds nicer. Product names and proper titles keep their official capitalization; ordinary headings, labels, and actions use sentence-style capitalization.

## Core writing rules

- **Sentence-style capitalization is the default** for headings, titles, labels, banners, buttons, and similar interface elements. Capitalize only the first word and proper nouns or proper titles. Do not use title case for ordinary controls, and avoid all-caps strings.
- Write plainly and directly. Headings and button labels identify the action or topic; supporting text explains only what the user needs to decide or act. Remove filler, repeated context, and wording that only restates the control's visual appearance.
- Prefer a specific verb and object over an abstract noun. Name the action the button performs and keep the same label through the resulting confirmation, notification, or error.
- Keep copy concise, but do not replace clarity with abbreviations. Use the same term consistently across screens, validation, help, and notifications. Keep text ready for translation: complete sentences, no unexplained acronyms, and no meaning that depends on wordplay or a fixed English string width.
- When one sentence refers to a control, refer to its visible label or role rather than telling a screen-reader user to "click here" or "see the button on the right". Link text and button text should make sense when read on their own.

## Field, action, and error copy

- **Labels and helper text:** Write a label that names the data requested, and keep helper copy to the short format or constraint the user needs. General label, placeholder, and validation rules are owned by `web-forms-and-recovery`; the required/optional convention and Carbon helper-text and fluid-input tooltip behavior are owned by `carbon-components-and-patterns`.
- **Required and optional wording:** Follow the field convention chosen under `carbon-components-and-patterns` and the status presentation in `web-forms-and-recovery`. Write any explanation or marker text plainly so the user does not have to infer what the symbol means.
- **Field validation:** For field-level error wording, timing, placement, focus, and announcement, follow `web-forms-and-recovery`. Use the notification structure below when the same failure is reported in a Carbon notification.
- **Buttons and dialogs:** Use `{verb} + {noun}` for button labels whenever it makes the outcome specific, for example "Create workspace", "Download report", or "Delete model". Carbon allows short familiar labels such as Done, Close, Cancel, Add, or Delete only when the context is unambiguous; do not use a noun alone as the button label. Dialog confirmations should describe the result (Delete, Save, Publish) instead of vague OK or Done. Keep the title, primary button, and resulting notification aligned to the same action.
- **Destructive confirmations:** Name the exact object and irreversible consequence. The title and action label must both make the destructive act clear; "Are you sure?" alone is not sufficient. Keep the button action exact and consistent with what is actually deleted, removed, or replaced.

### Component-level copy

- **Checkbox, radio, and toggle:** Keep option labels concise (fewer than three words recommended). Toggle state text is three words or fewer and uses adjectives rather than verbs; keep the visible label constant and change only the On/Off state text.
- **Accordion, breadcrumb, progress:** Accordion titles are brief and clear. Breadcrumb links are short and name their destination. Progress indicator step labels use one or two words in verb-plus-noun form such as "Configure IdP", not vague labels such as "Processing"; optional or error detail goes in helper text.
- **Date, time, file, and tag copy:** The label names the date or time requested, and the expected format appears in the label or helper text, not only in a placeholder. Use uppercase "AM"/"PM" without periods in 12-hour time, and state a timezone when a specific time is meant. File uploader descriptions state allowed file types and size limits; per-file errors say how to fix the problem; delete controls name the file. Tag titles use a few words (under 20 characters where possible).
- **Search, status, and login wording:** Search uses a short, useful placeholder rather than a separate visible label, and its scope options use "All" or "Any" where a default scope applies. Status labels must carry the meaning without relying on color. The login page heading is "Log in", the first primary action is "Continue", and an invalid user ID or password gets the same generic message so the page does not reveal whether an account exists.

## Notifications and status messages

- Keep a notification title short and specific. It says what happened or what the user needs to know; the body explains only the relevant detail and next step. Use the notification meaning to set the tone: information is neutral, success acknowledges completion, warning explains a risky choice, and error states a failure. A callout is guidance, not post-action success or error feedback.
- **Notification errors:** For a Carbon notification that reports a failure, the title states what stopped or cannot be done. The body gives the recovery action or troubleshooting step. A user action is mandatory for an error message. When a relevant destination exists, use an actionable notification and link to the place where the user can recover, rather than telling them to "resolve the error".
- **Long messages:** If an inline or toast notification needs more than two lines, use the actionable form with a short summary and a "View more" link that opens the detailed message or the place to act. Do not try to fit a paragraph into a toast.
- **Actionable notifications:** Use a verb-led label that names the single next step. Keep one action per notification. If the toast disappears, verify that the same destination remains reachable elsewhere; wording cannot repair a disappearing sole route.
- **Callouts:** Use sparingly for information or a warning the user should see before acting or while reading. The title can be omitted when the body is already quick to scan and the title would only repeat it. Keep the callout next to the content it affects and do not stack callouts.
- Status icons and colors are chosen by the component. Write status copy so its meaning survives for readers who do not perceive the icon or color; acceptance belongs to `web-accessibility-and-themes`.

## Empty states, tables, and data labels

- **Empty-state title:** Use a short, specific, preferably positive statement of the state. Prefer "Start by adding a data asset" or "No data assets yet" over an abrupt negative message. Do not use a cute title that hides what is missing.
- **Empty-state body:** Explain what will appear when the region has data and what the user can do next. If the user must act, point to the action with a clear button or link. For no search results, say how to adjust the query or filters; for an error, name the permissions, configuration, or system issue and the available correction. Do not offer a generic "Try again" when the cause calls for a specific step.
- **Tables:** Titles and descriptions use sentence case and say what the rows have in common. Column headings are sentence-case and usually one or two words; wrap to a second line before truncating, and provide the full heading in a tooltip when it is clipped. Do not use ambiguous date or unit labels; follow IBM number and measurement conventions.
- Avoid writing instructions that assume the user can see a pointer, color, or layout position. If the interface says "select the row", identify the row; if it says "choose the highlighted item", name the item. Accessibility behavior and technical announcement are owned by `web-accessibility-and-themes`, but the wording must make those announcements usable.

## Review checklist

- Is every label, action, state, and error phrased in the product's existing vocabulary and sentence case?
- Can a user identify what to do next from the button, error, empty state, or notification without guessing?
- Does any essential instruction exist only in a placeholder, tooltip, color, icon, or visual position, other than Carbon's documented fluid-input tooltip treatment?
- Is the explanation for required or optional fields clear, without an unexplained symbol? Are labels worded as requests for specific information?
- Does a dialog name the result, and does a destructive action name its object and consequence?
- Does a table title say what the rows share? Are column headings short, sentence case, and complete when shown in full?
- Are links, buttons, and errors meaningful when read aloud or out of context? Is the action and destination clear?

## Related skills

- `ibm-design-language`: typographic family, alignment, tracking, and scale; overall IBM voice context.
- `carbon-design-foundations`: visual type tokens and hierarchy; status colors and tokens.
- `carbon-components-and-patterns`: which component, variant, placement, and sequence to use.
- `carbon-react`: how to wire labels, helper text, errors, and notification content to props.
- `carbon-web-components`: the same label, helper-text, error, and notification wiring for Web Components.
- `carbon-for-ai`: AI transparency and explainability wording and the AI label.
- `carbon-data-visualization`: chart titles, axis titles, units, legends, and dashboard copy.
- `carbon-getting-started`: design resources and contribution context.
- `carbon-visual-review`: rendered review checklist and reporting.
- `web-forms-and-recovery`, `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`: validation behavior, semantics, contrast, announcements, and inclusive access.

## Sources

Official sources consulted on 2026-12-23 (Asia/Shanghai):

- [Carbon: Content](https://carbondesignsystem.com/building-blocks/foundations/content), including its links to [IBM Style: Language and grammar](https://www.ibm.com/docs/en/ibm-style?topic=language-grammar), [Capitalization](https://www.ibm.com/docs/en/ibm-style?topic=grammar-capitalization), [Terminology](https://www.ibm.com/docs/en/ibm-style?topic=grammar-terminology), [Punctuation](https://www.ibm.com/docs/en/ibm-style?topic=punctuation), and [Numbers](https://www.ibm.com/docs/en/ibm-style?topic=numbers-measurement), plus [IBM Accessibility content design](https://www.ibm.com/able/toolkit/design/content)
- [Carbon Button: Content](https://carbondesignsystem.com/building-blocks/core/components/button) for action-label structure and wrapping
- [Carbon Forms pattern](https://carbondesignsystem.com/building-blocks/core/patterns/forms) and [Text input](https://carbondesignsystem.com/building-blocks/core/components/text-input) for labels, helper text, placeholder, required/optional consistency, and field errors
- [Carbon Notifications pattern](https://carbondesignsystem.com/building-blocks/core/patterns/notifications) and [Notification](https://carbondesignsystem.com/building-blocks/core/components/notification) for title/body, error recovery, two-line rule, actionable links, and callout status
- [Carbon Empty states](https://carbondesignsystem.com/building-blocks/core/patterns/empty-states) for title, body, actions, and empty-state types
- [Carbon Data table](https://carbondesignsystem.com/building-blocks/core/components/data-table) for title, description, and column labels
- [Carbon Dialogs](https://carbondesignsystem.com/building-blocks/core/patterns/dialogs), [Modal](https://carbondesignsystem.com/building-blocks/core/components/modal), and [IBM Design Language: Type basics](https://www.ibm.com/design/language/typography/type-basics) for sentence case, confirmations, and titling

The component-level copy rules added on 2026-12-25 came from the Carbon component Guidelines pages for [Accordion](https://carbondesignsystem.com/building-blocks/core/components/accordion/guidelines), [Breadcrumb](https://carbondesignsystem.com/building-blocks/core/components/breadcrumb/guidelines), [Checkbox](https://carbondesignsystem.com/building-blocks/core/components/checkbox/guidelines), [Date picker](https://carbondesignsystem.com/building-blocks/core/components/date-picker/guidelines), [File uploader](https://carbondesignsystem.com/building-blocks/core/components/file-uploader/guidelines), [Progress indicator](https://carbondesignsystem.com/building-blocks/core/components/progress-indicator/guidelines), [Radio button](https://carbondesignsystem.com/building-blocks/core/components/radio-button/guidelines), [Tag](https://carbondesignsystem.com/building-blocks/core/components/tag/guidelines), and [Toggle](https://carbondesignsystem.com/building-blocks/core/components/toggle/guidelines), and the [Search](https://carbondesignsystem.com/building-blocks/core/patterns/search) and [Login](https://carbondesignsystem.com/building-blocks/core/patterns/login) pattern pages.

The linked IBM Style and IBM Accessibility pages were not read in full during this review; follow their current editions for decisions this file hands to them. Carbon pages consulted were updated between 2026-08-11 and 2026-10-15; the component pages added on 2026-12-25 were updated between 2026-09-30 and 2026-10-15.
