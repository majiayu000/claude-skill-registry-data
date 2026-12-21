---
name: ui-quality
description: Build or review user interfaces that are accessible, responsive, complete in every state and consistent with the design system, with clean component code. Use for any new or changed screen, component, form, table, dialog or navigation, or when the user says the UI feels off, unfinished or hard to use.
metadata:
  stage: ui
---

# UI quality

A screen is finished when it works for every user, in every state, at every size.

## Before coding

1. **Name the one main task** of the screen. It gets the strongest visual weight.
2. **Reuse first.** Look for the component, token and pattern the project already has. Add
   a new one only when none fits, and say why.
3. **List the states** in the table below. Design them now, not after the happy path.

## States

| State | Must show |
| --- | --- |
| Loading | Layout that does not jump. No spinner for waits too short to notice |
| Empty | Why it is empty and the next action |
| Partial, long, huge | Truncation, wrapping, paging. Test a long name and 1,000 rows |
| Error | What happened, what the user can do, and their input still there |
| No permission | What is missing and whom to ask |
| Success | Confirmation close to the action |
| Offline or slow | No lost input, no double submit |

## Accessibility

Target WCAG 2.2 level AA. Details: [references/accessibility.md](references/accessibility.md).

- Native elements first: `button`, `a`, `label`, `dialog`, `table`.
- Everything works with the keyboard, in a sensible order, with a visible focus ring.
- Every control has an accessible name. Every input has a visible label.
- Text contrast 4.5:1, large text and control edges 3:1. Color is never the only signal.
- Respect reduced motion.

## Layout

- Check at 320, 768, 1280 pixels and a wide screen, and at 200% zoom. No sideways page
  scrolling.
- Spacing and type come from the project's scale. Related things sit closer together.
- Desktop apps: also check a small window, a resized window and high-DPI scaling.

## Forms

- Ask only for what is needed. Use the right input type and autocomplete.
- Validate on leaving a field or on submit, not on every key. Put the message next to the
  field and say how to fix it.
- Keep input after an error. Prevent double submits.
- Destructive actions name what will be lost. Prefer undo to a confirmation dialog.

## Words

Buttons say what they do: "Export orders", not "Submit". Errors say what to do next. One
name per thing across the app.

## Component code

- Separate data loading from display. A display component gets its state as props, so that
  every state can be rendered in a test or gallery.
- One tagged status value instead of several booleans such as `isLoading` and `isError`.
- No raw colors or sizes. Use `tailwind-tokens` or the project's token system.
- React: `react-best-practices`. Slow screens: `performance`.

## Prove it

1. Reuse current captures for the same build, data and viewport. Use `drive-app` for missing states and widths.
2. Do the main task with the keyboard only.
3. Run the project's accessibility checker if it has one. Automated tools find only part
   of the problems.
4. Run `visual-check` once when comparing with a design or a previous version.

## Output

When building: the screen plus captures of its states. When reviewing: findings with
severity, `path:line` or a capture, who is affected, and the fix. A blocked keyboard or
screen-reader path in the main task is a major finding.
