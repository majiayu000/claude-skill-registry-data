---
name: accessibilite-ux
description: Make web and mobile interfaces accessible and usable (WCAG 2.2 level AA) - semantics, keyboard, focus, contrast, labels, screen readers, forms, motion, touch targets - and verify it with tools and tests. Use when creating or reviewing a screen or a component.
---

# Accessibility and user experience

## Goal
An interface usable by everyone, including with a keyboard, a screen reader, low vision or a small screen. Target: WCAG 2.2 level AA.

## Checklist
**Structure**
- [ ] Semantic elements (`button`, `a`, `nav`, `main`, `h1`…`h6` in order), page language declared.
- [ ] A single `h1` per page, headings that describe the content.

**Keyboard and focus**
- [ ] Everything is usable with the keyboard (Tab, Shift+Tab, Enter, Space, Esc).
- [ ] Visible focus, logical order, no trap; focus managed when modals open and close.

**Perception**
- [ ] Contrast ≥ 4.5:1 for text, ≥ 3:1 for large text and components.
- [ ] Information does not rely on colour alone.
- [ ] Useful alternative text for informative images, empty (`alt=""`) for decorative ones.
- [ ] Zoom to 200% without losing content; fluid layout.
- [ ] `prefers-reduced-motion` respected; no flashing.

**Forms**
- [ ] Every field has an associated label; help and errors linked (`aria-describedby`).
- [ ] Explicit error messages, announced, without clearing the input.
- [ ] Suitable field types (`email`, `tel`) and `autocomplete`.

**Mobile**
- [ ] Touch targets ≥ 44×44 pt (iOS) / 48×48 dp (Android).
- [ ] `accessibilityLabel`/`contentDescription` on icons, correct roles, dynamic font sizes respected.

**ARIA**
- Use ARIA only when no native element fits; a clickable `div` is not a button.

## Verify
- Contrast: `node .agents/skills/design-ui-fondamentaux/scripts/contraste.mjs "<text>" "<background>" --corriger` (exact ratio and a compliant colour suggested).
- Automated: axe-core (`@axe-core/playwright`, `jest-axe`), Lighthouse, eslint-plugin-jsx-a11y.
- Manual: full keyboard journey, screen reader (NVDA, VoiceOver, TalkBack), 200% zoom.
- Automated tools detect about a third of the problems: manual testing remains necessary.

## UX: states to plan for
Loading (skeleton), empty (with a suggested action), error (human message + retry), success (confirmation), offline (mobile).
