---
name: web-tables-and-filters
description: "Design or review dense Web data tables, sorting, filtering, pagination, selection, bulk actions, and overflow behavior; use when tabular data in PC admin, SaaS, or analytics work must remain readable and operable with keyboard, screen reader, narrow viewports, and compact density."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Web tables and filters

Source markers `[S#]` resolve in `web-review-and-handoff`.

## Choose the right structure

- Use a data table only when users must compare several dimensions by scanning columns and sorting rows.
- Prefer a task list, card summary, or narrow-screen view with on-demand detail when sequential reading fits the content better.
- Do not force all readable content into fixed-height cells merely to make the interface look compact.
- Use native `table`, `th`, and `caption` semantics for data tables, and associate each header with its column data. [S2]
- Reserve ARIA `grid` for complex interactive grids that need two-dimensional cell navigation, and implement its keyboard model fully.
- Do not build a table from a pile of `div` elements.
- Give every table an understandable name or title.
- Make row identifiers and units clear.
- Format values consistently with fixed patterns and uniform decimal places, especially currency, percentages, dates, and right-aligned figures.

## Sorting, filtering, pagination, and selection

### Sorting and filtering

- Express a sort control as a focusable button or link in the column header.
- When the sort changes, update both `aria-sort` and the visible direction. Never rely on arrow color alone.
- After sorting or filtering, tell the user that the result count has updated.
- Make applied filters visible, removable, and shareable.
- Show active criteria as removable chips or an explicit summary, with a Clear all control.
- On wide screens, filters may live in a side rail. On narrow screens, use a drawer or scrollable panel that keeps current selections visible.
- Typing a keyword, changing a filter, and paging must not clear one another's state.
- If filtering applies immediately, announce the updated results and avoid interrupting screen readers on every keystroke.
- If filters require an explicit Apply action, keep the unapplied draft available and provide Reset.
- Keep the filter panel and result region aligned in both visual and DOM order.

### Pagination, selection, and bulk actions

- Make pagination, page size, sorting, and the current page keyboard-operable and readable by screen readers.
- After a page change, move focus to the results heading or the start of the table and report the range and total, for example "Showing x-y of n".
- When selection persists across pages, show the total selected count and scope explicitly.
- If changing filters or the data source will clear selection, warn first or state the scope plainly.
- The bulk-action bar must show how many items are selected, the scope of the action, what will happen, and a way to deselect.
- Keep destructive actions visually separated from ordinary ones.
- Use different wording for "selected on this page" and "all matching the current filters"; never let "select this page" masquerade as "select all filtered results".

## Overflow, fixed columns, and density

- A table may sit in a horizontally scrollable container, but keyboard and screen-reader users must still reach hidden columns.
- Make the container focusable with an accessible name, signal that more columns exist, and do not hide the scrollbar where it cannot be discovered.
- Data tables may scroll horizontally because of their genuine two-dimensional relationships; the rest of the page must still reflow. [S1; WCAG SC 1.4.10]
- Sticky headers and fixed columns must not cover a focused cell, menu, or error text. [S9; WCAG SC 2.4.11]
- Reserve space for anchor jumps and focus scrolling so sticky bars never completely obscure the focused item. [S9]
- If product settings offer compact and standard row density, do not make body text unreadably small.
- Compact mode must still preserve legible labels, focus rings, and pointer targets.
- When a row has more than 2-3 inline actions, place the extras in a menu with an accessible name. An ellipsis that appears only on hover is never the sole entry.
- Provide a way to inspect full values when headers are empty, fields are truncated, or IDs and text are long: for example, expand, a tooltip that is focusable and dismissible, or a detail view.
- Do not depend on hover alone or on `title` to reveal values or essential information.
- Selection and highlighting must not rely on background color alone; pair them with a checkmark, icon, text, or the corresponding accessible state.

## Related skills

- `web-task-flows-and-states` is the Web family entry for task scope and page states; `web-review-and-handoff` owns the `[S#]` source table and review route.
- `web-responsive-and-input` covers narrow-viewport alternatives; `web-keyboard-focus-and-dialogs` covers focus, overlays, and pointer targets; `web-accessibility-and-themes` covers semantics, non-color cues, and reflow.
- `tob-visual-review` or `toc-visual-review` checks the visual layer; `app-visual-roles-and-icons` holds the shared dark-theme fallback.
