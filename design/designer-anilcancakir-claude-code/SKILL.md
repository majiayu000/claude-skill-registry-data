---
name: designer
description: "Design screen-first: DESIGN.md, variants and screens, reviewed in the hub."
when_to_use: "Use when the user wants to design before coding, or asks for mockups, screen variants, a UI flow or design system."
---

# ac:designer

The design-first flow. You run it on the main thread: settle the visual direction in `DESIGN.md`, plan the flow, show the user three variants wherever a new pattern starts, and draw every other screen from shared components in that pattern. Screens are self-contained HTML files under `.ac/design/screens/`, built from partials in `.ac/design/components/` by `ac design build`, and every screen, variant set and open question goes to the user through the review hub (`ac:review-hub`). The drawing itself goes to `ac:design-drafter`, a cheaper agent; you brief it, check its output, present it and handle the answers. Code comes later, through `ac:frontend-design`, once the user asks for it.

## Standing rules

These hold for the whole run and sit first so a compaction keeps them.

- `DESIGN.md` is the contract. Screens use its tokens only, through the CSS variables and classes `ac design build` inlines (`var(--color-primary)`, `.type-headline-md`, `.ds-button-primary`); a literal hex, font or radius in a screen is a defect. A new value goes into `DESIGN.md` first.
- Components first. A part that appears on two screens is a component partial; a change to it is made once and rebuilt into every screen. Never copy a part between screens by hand.
- Three variants where a pattern starts: a new concept, the first screen of a kind (the first list, the first detail, the first form) or a visual direction. The user's pick becomes the pattern. A screen that follows a chosen pattern is drawn once and goes straight to approve or revise.
- Draw it yourself by default, through `ac:design-drafter`. Use Stitch only where it earns its cost: a new concept that needs exploration beyond the components, image-heavy or illustrative screens, or when the user asks. Reach Stitch only through `ac stitch` (it uses `STITCH_API_KEY`), never through Stitch MCP tools even when they are listed. Generation is slow, spends the user's quota and is never retried blindly.
- Each project has its own Stitch project, resolved by `ac stitch project`, which also imports `DESIGN.md` as its design system and re-imports it when the file changes. Never point two repositories at one Stitch project.
- Stitch output is raw material in `.ac/design/stitch/`. Present it by its `.png`, never its `.html`: Stitch's HTML loads a CDN script, and an HTML artifact runs on the review page's own origin. After the user picks a Stitch variant, the drafter rebuilds it from components and tokens before it becomes the pattern.
- Everything the user judges goes through the hub, with the rules of `ac:review-hub`: a `--brief` on every item, options with a recommendation and an example on every decision, never an answer on the user's behalf.
- Ask the user, through the hub or `AskUserQuestion`, only for a preference, a priority or a tradeoff; take the obvious default yourself and say so.

The CLI is `node "${CLAUDE_PLUGIN_ROOT}/cli/ac.js"`, written `ac` below. Invoke `ac:review-hub` now if it is not loaded: phases 3 to 6 use its serve, watch and answer loop.

## 1. Set up

```bash
ac design init          # .ac/design/{components,screens,prompts}/
ac review init --title "<project>" --lang <the language you speak with the user>
```

Read `DESIGN.md` at the project root, the files in `.ac/design/`, and `ac review list` when a hub exists: a later session continues from what is there. A `DESIGN.md` that describes architecture rather than visual identity counts as none.

## 2. Direction (no visual DESIGN.md yet)

1. Spawn `ac:design-director` in `directions` mode with the audience, the job, the platform, the content and any taste the user stated.
2. Brief `ac:design-drafter` to draw the same key screen once per direction (`.ac/design/screens/direction-a.html` ...). With no `DESIGN.md` yet, each screen carries its direction's values in its own `<style>` block under the same variable names the build would emit (`--color-primary`, `--rounded-md`).
3. Present them as one decision with `--option-src` per direction (the director's recommendation marked) and wait for the choice.
4. Write `DESIGN.md` from the chosen direction through `ac:design-md-writer`, including a `components` section for buttons, inputs, cards and list rows, then archive the direction screens.

With a visual `DESIGN.md` in place, skip this phase.

## 3. Flow and scope

List the screens the feature needs with the user's words as the source. Register each as a planned hub item, linked into the flow, so the user sees the whole map before anything is drawn:

```bash
ac review add checkout --group shop --name "Checkout" --status planned \
  --body "Cart summary, address, pay button." --link paid="Pay" --meta kind=pattern
```

Mark each screen `kind=pattern` (starts a pattern: three variants), `kind=follow` (drawn once in a chosen pattern) or `kind=spec` (described only, no drawing yet). Put open product questions (navigation shape, what a screen must hold) as hub decisions before drawing what depends on them.

## 4. Draw

Brief `ac:design-drafter` in batches of related screens; independent batches can run in parallel. Each brief names: the screens (stem, purpose, real copy, states to show), the pattern each follows or that it is a variant set, the viewport width, and the components that exist. Read `${CLAUDE_SKILL_DIR}/references/drafter-brief.md` for the brief shape.

When the batch returns, run `ac design build --check` and `ac design build`, open one screen to confirm it renders, then present. The build also writes `<stem>.png` beside each new or changed screen with the installed Chrome, at the width in the screen's `<meta name="ac:width" content="1280">` (390 px without one); with no Chrome it warns and skips. That still is what the repository's `.ac/review/README.md` shows.

- Variant set: one decision, `--option-src "<label>::.ac/design/screens/<stem>-a.html"` per variant, `--width` for the viewport, the recommended variant marked.
- Single screen: `ac review add <stem> --src .ac/design/screens/<stem>.html --width <px> --brief "..."`, replacing its planned entry; add `--still .ac/design/screens/<stem>.png` when the build wrote one.

For Stitch, read `${CLAUDE_PLUGIN_ROOT}/skills/frontend-design/references/stitch.md` first (the `ac stitch` commands, the prompt shape, what to do on a timeout).

## 5. Answers

Follow `ac:review-hub`. For this flow in particular:

- `CHOSE` on a variant set: the chosen variant becomes the pattern. Archive the other variants' files from the plan, record the choice on the screen items that follow it, and brief the drafter to turn the chosen screen's new parts into components.
- `REVISE` on a screen: when the fix belongs to a component or a token, change the component or `DESIGN.md`, rebuild, and run `redrawn` on every item whose screen changed, saying it came from that component. Otherwise brief the drafter on that screen only.
- After `DESIGN.md` changes, run `ac stitch project` before the next Stitch call so the design system there matches.

## 6. Hand-off

When the user approves the screens and asks for code, invoke `ac:frontend-design` with `DESIGN.md`, the approved screen files and the components as the source. Before you report, every open revision is redrawn or explained, `ac design build --check` passes, and `.ac/design/`, `.ac/review/` and `DESIGN.md` go into the same commit.

## References

| File | Read when |
|---|---|
| `${CLAUDE_SKILL_DIR}/references/drafter-brief.md` | Briefing `ac:design-drafter` |
| `${CLAUDE_SKILL_DIR}/references/components.md` | Writing or reading a component partial, markers, the tokens block, or a build error |
| `${CLAUDE_PLUGIN_ROOT}/skills/frontend-design/references/stitch.md` | Any Stitch call: `ac stitch` commands, the per-project rule, prompt shape, timeouts |
