---
name: web-review-and-handoff
description: "Run a Web experience review and prepare its handoff and source record; use when auditing a browser interface, defining P0 blockers, collecting before-and-after evidence, or handing design, accessibility, implementation, and unverified items to another team."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Web review and handoff

## Review flow

1. Restate the user role, scenario, primary task, and success criteria in one sentence. Confirm whether the scope is a visual-only walkthrough or a full experience review. If invited only to review, do not modify files without an explicit request.
2. Before changing anything, preserve the failing baseline: page version, browser and operating system, viewport and zoom, theme and high-contrast state, font settings, data, permission and input state, and reproduction steps. Follow `ui-evidence-and-recheck` for evidence format and `evidence-and-troubleshooting` for rules on establishing current facts.
3. Walk the main path with real content. Cover at least one normal role and one restricted role, and inject abnormal conditions: slow first load, partial refresh, true empty and zero results, API failure, loss of network, session expiry, repeated clicks, very long text or IDs, maximum zoom and small viewport, keyboard Tab order, screen reader, and dark, forced-colors, and reduced-motion modes where supported. A desktop review uses at least one real screen-reader combination; automated scanning is never a substitute.
4. Record each finding with an ID, location and condition, actual result, expected basis (a section of this skill set, a WCAG SC, or a project standard), evidence path, impact, and priority: P0 blocker, P1 obvious problem, or P2 improvement opportunity. State a recommended disposition. Never classify a personal preference as P0.
5. Give findings to the user for triage. Only items the user accepts into the current scope become part of the delivery contract. A P0 that blocks an accepted goal must be fixed first or escalated for a decision; for P1 and P2, record whether the item is accepted, deferred, or declined and why. Process constraints belong to `delivery-and-review-workflow`.
6. Fix by finding ID, then rerun under the same conditions and retain before-and-after evidence. List unverified, not-run, and still-failing items separately; never report them as all passing.

## Common P0 findings: fix first

- A core task cannot be started, continued, or completed with the keyboard alone; focus is invisible, trapped, or fully covered by sticky content or an overlay.
- A critical control has no accessible name or is overridden by incorrect semantics, leaving users unsure what it is or what state it is in.
- A failed form submission has no understandable error, errors are not associated with their fields, or no correction path exists; entered data is lost on a recoverable error.
- Opening a modal does not move focus in, closing does not return it, the background remains keyboard- or screen-reader-operable, or closing causes unexpected data loss.
- Body text or critical controls lack contrast against their background, or state, required status, error, or selection is conveyed only by color.
- At minimum zoom, key content or actions are clipped or unreachable; a permission or session failure has no recovery path.
- Critical operations such as submit and delete can be silently repeated or lose data, or a destructive action lacks confirmation, undo, or recovery protection.

## One-page Web experience handoff

| Item | Required content |
|---|---|
| Goal and scope | Roles, scenarios, primary task, success criteria, target browsers and viewports, and whether H5 and dark mode are included. |
| Information architecture and navigation | Primary entry, hierarchy and selected-state rules, deep-link, Back and reload behavior, document titles, and landmarks. |
| Page inventory and states | For each page: first load, partial refresh, true empty, no results, load failure, offline, partial failure, no permission, read-only, and submitting, succeeded, or unknown outcome. |
| Tables and filters | Table versus list choice, sorting and pagination, fixed columns, filter retention and clearing, selection scope, bulk actions, and empty states. |
| Forms and recovery | Field labels and help, validation timing, error summary and inline associations, focus, draft and Back behavior, duplicate-submission protection, and irreversible actions. |
| Feedback and overlays | Which cases use inline content, a drawer, or a modal; focus entry, cycling, and return; non-modal overlays; and the status-notification method. |
| Keyboard and screen reader | Main-path Tab order, visible focus and scroll padding, APG patterns for menus, tabs, and dialogs, and accessible names, states, and announcements. |
| Responsive behavior and themes | Content breakpoints and container behavior, minimum viewport and zoom, pointer targets, and dark, high-contrast, forced-colors, reduced-motion, and reduced-transparency behavior. |
| Permissions, errors, and trust | What restricted roles can do, alternatives and recovery after denial or expiry, error wording, and protection for irreversible actions. |
| Visual and implementation split | Light-theme visuals from `tob-color-and-brand` and `tob-visual-review` for ToB, or `toc-brand-and-color` and `toc-visual-review` for ToC, or the existing design system; the sole dark source (existing design system or the `app-visual-roles-and-icons` shared fallback), token owners, and open decisions; handoffs to `code-clarity-and-types`, `error-handling-and-diagnostics`, `code-change-practices`, `async-state-and-retries`, `testing-strategy`, and `ui-evidence-and-recheck`. |
| Acceptance and evidence | Acceptance matrix, P0/P1/P2 findings, accepted scope, locations of baseline and after-change evidence, unverified items, and owners. |

## Official sources and provenance

Access date for the source notes: 2026-12-18 (Asia/Shanghai). The notes record that all sources below were actually retrieved successfully with `web_fetch`. They are W3C or W3C WAI publications. The [S1]-[S10] markers used by the Web skill set resolve in the table below.

| Key | Official source | What it supports |
|---|---|---|
| S1 | [Web Content Accessibility Guidelines (WCAG) 2.2 - W3C Recommendation](https://www.w3.org/TR/WCAG22/) (2024-12-12) | AA baseline; SC 1.4.3 text contrast (4.5:1 normal, 3:1 large); SC 1.4.1 non-color cues; SC 1.4.4 text resize to 200%; SC 1.4.10 Reflow (320 CSS px wide / 256 CSS px high, with exceptions for genuinely two-dimensional data tables and similar regions); SC 2.1.1 keyboard; SC 2.4.7 visible focus; SC 2.4.11 Focus Not Obscured (Minimum), AA; SC 2.5.7 dragging alternatives; SC 2.5.8 Target Size (Minimum), 24x24 CSS px with exceptions; SC 3.3.7 Redundant Entry; and related focus, target, content-on-hover-or-focus, and state semantics. |
| S2 | [ARIA Authoring Practices Guide (APG) home](https://www.w3.org/WAI/ARIA/apg/) | Native semantics first; landmarks; accessible names and descriptions; common widget patterns and keyboard support; custom controls must do more than look right. |
| S3 | [APG - Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | On open, focus moves in; Tab and Shift+Tab stay inside; Escape closes; on close, focus returns to the trigger or logical next position; `aria-modal="true"` only when the background is genuinely blocked and visually dimmed; an accessible name is required. |
| S4 | [WAI Forms Tutorial - home](https://www.w3.org/WAI/tutorials/forms/) | Labels, `fieldset`/`legend`, instructions, and accessible error associations; ask only for information needed for the task; conditional time limits must be closable or extendable. |
| S5 | [WAI Forms Tutorial - Validating Input](https://www.w3.org/WAI/tutorials/forms/validation/) | Be tolerant of input formats; client-side validation never replaces server-side validation; errors explain how to fix the input; confirmation for irreversible actions and undo for reversible ones; let users review input (SC 3.3.1, SC 3.3.4, and related criteria). |
| S6 | [WAI Forms Tutorial - User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/) | Overall and inline feedback after submission; error lists give the field label, reason, and correction and link to the field; live regions or `role="alert"` for dynamic errors; `aria-describedby` links error text to its field; avoid excessive interruption while typing; focus may move to an invalid field. |
| S7 | [Understanding SC 1.4.10: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | At an equivalent 320 CSS px wide by 256 CSS px high viewport, no two-dimensional scrolling is needed; data tables, maps, and other genuinely two-dimensional areas may be local exceptions while surrounding content still reflows. |
| S8 | [Understanding SC 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | Pointer targets at least 24x24 CSS px, including the conditions and exceptions for spacing, equivalent controls, inline targets, and similar cases. The recommendation for larger primary touch-H5 actions is design guidance, not a WCAG number. |
| S9 | [Understanding SC 2.4.11: Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) | A keyboard-focused component must not be completely hidden by author content; watch sticky headers and footers, non-modal overlays, and translucent masks; keep focus in view. |
| S10 | [Understanding SC 3.3.7: Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) | Do not ask again for information already supplied in the same flow; auto-populate it or let the user choose to reuse it, apart from exceptions such as required security or expired information. |

- **Requirements versus guidance.** WCAG 2.2 is a technical accessibility standard and is the normative baseline for the SC-cited rules here; it is not a legal opinion. A contract, applicable law, or organizational policy that demands more takes precedence. APG patterns and WAI tutorial advice are practical W3C/WAI authoring guidance, but only rules explicitly tied to a WCAG SC are stated as standard requirements. Workflow order, review priorities and severity, the handoff template, recommended touch target size, priority ordering, and checklists are design guidance in this skill set, not W3C text.
- **Scope of the evidence.** Page-state, table, form, focus, responsive, and related recommendations synthesize the listed sources and the guidance built on them. No claim is made that a particular enterprise admin product or framework has passed item-by-item certification.
- **Values and failed retrieval.** Color values, type scale, spacing, and layout recipes are not defined here; light visual direction belongs to ToB/ToC visual skills or the project's existing design system. The source notes report that [web.dev/articles/vitals](https://web.dev/articles/vitals) timed out and was not read, so no unverified performance threshold is included.

## Related skills

- `web-task-flows-and-states` is the Web family entry for task scope and page-state coverage; this skill, `web-review-and-handoff`, owns the `[S#]` table above and the review and handoff route.
- Behavioral review draws on `web-tables-and-filters`, `web-forms-and-recovery`, `web-keyboard-focus-and-dialogs`, `web-accessibility-and-themes`, `web-responsive-and-input`, and `web-permissions-and-trust`.
- For the visual layer, use `tob-visual-review` or `toc-visual-review`; `app-visual-roles-and-icons` holds the shared fallback when no design system exists, and `interaction-motion` owns motion design.
- `ui-evidence-and-recheck` and `evidence-and-troubleshooting` cover evidence and current facts; `testing-strategy` covers test choices; `delivery-and-review-workflow` owns the delivery process. Implementation handoffs go to `code-clarity-and-types`, `error-handling-and-diagnostics`, `code-change-practices`, and `async-state-and-retries`.
