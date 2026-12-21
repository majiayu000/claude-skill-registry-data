---
name: ui-consistency
description: Create or review dialogs, forms and screens against established UI patterns. Use for interaction and visual regressions, UI kit migrations, screenshot changes or consistency audits.
---

# UI consistency

## Purpose

Preserve familiar behavior and appearance when an agent adds or changes a graphical interface.

## When to use

Use this for a new screen, changed interaction, disputed screenshot or cross-screen audit. For a small text change, check the affected layout and translations directly.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Read applicable `AGENTS.md` or `AGENTS.MD`, the relevant `S.md` and user flows in `md_specs/`. Look for approved examples in the design system, UI kit and current application. Check past runs in `md_protocols/` and exceptions in `md_reviews/` or local equivalents. Find the UI harness and supported themes, locales and window sizes.

## When to ask before acting

If approved patterns conflict and the choice changes user behavior, ask before implementing it. For example, “Should Enter submit the form or insert a line break in this field?” If a screenshot differs and the visual change lacks approval, show the difference before replacing the reference. Keep an audit read-only.

## Procedure

1. Match the user's actions to a working example. A one-field “Create group” dialog may resemble “Create folder” more closely than “Manage group members.” Check whether the reference is current or a documented exception.
2. Identify the shared container, components, theme values, button roles, focus order, validation and error placement. Derive permissions and business rules from the new feature. For an implementation, reuse the existing pattern and isolate justified differences.
3. Compare the reference and candidate with equivalent fixtures. Cover initial, edited, invalid, waiting, server error, retry and success states as applicable. Include a long translation, supported light and dark themes and a narrower supported window.
4. Exercise keyboard and pointer paths. Check initial focus, tab order, Enter, cancellation, focus after errors and protection against repeated submission. Count requests and saved objects using disposable data.
5. Review screenshot differences with the same fonts, data, viewport and animation state. Keep the original baseline until the intended change is confirmed. Update only approved snapshots.

## Verification

For a single-submit form, delay the save response and press Enter twice. Expect one request. After a confirmed validation rejection with no write, correct the input and verify one successful save. If the reply was lost after a possible write, reconcile the original operation by key or receipt before any authorized retry. Count persisted objects in both cases. If execution is unavailable, state which interactions remain untested.

## Common failure modes

- Shared buttons can appear in the wrong order or have different keyboard behavior.
- A screenshot of a disabled button gives no evidence about the Enter handler.

## Stop conditions

Finish when the agreed states match the reference or each difference has a reason and a check. Stop before changing shared components or accepting new visual baselines outside the requested scope.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Identify the reference and differences. Separate code inspection, screenshots and observed interactions. For audits, give screens discovered, screens opened and states still unchecked.

## Related textbook sections

- [Choosing an approved dialog as a reference](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-ui-brief)
- [Reviewing appearance and interaction](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-ui-review)
- [Recovering after a lost response](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-recovery)
- [Using reference screenshots](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-ui-golden)
- [Auditing screens and extending a UI kit](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-ui-audit)
