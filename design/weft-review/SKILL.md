---
name: weft-review
description: Review and polish a weft design, and act on reviewer comments left on the canvas. Use when the user asks to address, resolve or reply to comments or feedback in weft, to QA, audit, critique, check or polish a screen, to make it look better or less generic, or to fix layout, overflow, contrast or consistency problems.
---

# Reviewing a weft design

`audit_artboard` finds mechanical faults (overflow, broken images, contrast, tap targets). It cannot tell you that a
screen is bland, generic or hard to use. A review covers both, using the design skills bundled in this plugin:
`impeccable` (critique rubric, craft floor, polish), `ui-ux-pro-max` (UX rules and the pre-delivery checklist) and
`frontend-design` (generated-looking defaults). They were written for code; apply their findings through the weft tools
below, and skip `impeccable`'s engine commands (`scripts/impeccable …`), detector and browser steps: `get_screenshot`
and `audit_artboard` replace them.

## Comments

1. `comments({ action: "list", status: ["open", "replied"] })` lists the threads, each pinned to a layer.
2. For each one: `inspect_nodes({ nodeIds: [nodeId] })` (and `get_screenshot` when it's visual), make the change in
   place (`update_styles`, `update_node`, or `write_html` with `mode: "replace"`, which keeps the thread), then
   `comments({ action: "reply", id, text })` saying what you changed. The reply links your edit so the reviewer can check or
   undo it. Only the user resolves a thread.
3. Something you need the user to decide: `comments({ action: "create", nodeId, text })` on the layer it's about.
4. Vague feedback ("make it pop", "feels off", "too busy") maps to an `impeccable` playbook: `bolder.md`, `quieter.md`,
   `distill.md`, `layout.md`, `typeset.md`, `colorize.md` or `delight.md` in `../impeccable/reference/`.

## Audit and critique

1. **Context.** `get_basic_info()`; if a Design.md is linked, `design_docs({ action: "get", name })`: the review judges
   the screen against it first. Note the screen's mode (Persuade, Operate, Read or Experience, see `impeccable`).
2. **Evidence.** `get_screenshot({ nodeIds: [artboardId], widths: [390, 1280] })` (the widths it ships at) and
   `audit_artboard({ nodeIds: [artboardId], checkContrast: true })`. The lint hints that `write_html` and
   `update_styles` return point out raw values that should be variables.
3. **Design review**, from the screenshot before reading the audit, so the mechanical findings don't steer your
   judgment:
   - Score Nielsen's 10 heuristics 0–4 and walk the two or three most relevant personas, using
     `../impeccable/reference/critique-rubric.md`.
   - Check the Verify and Refuse lists in `../impeccable/reference/craft-floor.md`.
   - Check `frontend-design`'s list of generated-looking defaults (`../frontend-design/SKILL.md`): would this screen
     look the same for any similar brief?
   - Go through the pre-delivery checklist in `../ui-ux-pro-max/references/pro-rules.md`.
4. **Report** briefly: what works, then each issue with a severity (P0 blocks use, P1 hurts most users, P2 is
   noticeable, P3 is polish) and the change you will make.
5. **Fix** everything in as few calls as possible: one `root_css` update for shared classes and variables, one
   `update_styles` with every layer change, one `update_node({ updates })` for text and names. Prefer fixing the
   shared class or variable over each layer. Messy absolute layouts: `manage_nodes` with `action: "align"` and
   `align: "tidy" | "distribute-h" | "distribute-v"`.
6. **Polish** last, with `../impeccable/reference/polish.md`: states, alignment, consistent gaps, copy.
7. Screenshot once more, compare with the first one, then `agent_session({ action: "finish" })`.

## What to check by eye

- Hierarchy: one clear focal point; the primary action is obvious within seconds.
- Spacing on the scale (`var(--space-*)`): tight within groups, generous between them, more above a heading than below.
- Type: a few sizes and weights from variables, body lines of 65–75 characters, no orphaned headline words.
- Colour: every colour from a variable, one accent used with intent, text contrast at least 4.5:1.
- Generated tells: eyebrow labels over every heading, identical card grids as page structure, gradient text, emoji as
  icons, numbered markers on content that isn't a sequence, fade-ups on every section.
- Motion: answers actions, has a reduced-motion fallback (`animation-principles`).
- Content that clips: set the artboard height to `fit-content`.
