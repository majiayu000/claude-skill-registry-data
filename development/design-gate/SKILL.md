---
name: design-gate
description: The rule every workflow follows for anything a person sees. Use before building, changing or reviewing any screen, state, control, transition or copy in any project, whether the work runs as /graph, /ship-ticket, /ship-design, one builder or inline, and when resuming a session that has screens in flight. It says where the values come from, what stops the work, who may say a screen matches, and what counts as progress.
---

# The design gate

The design is the source of truth and the app matches it 100%, small details, taps and transitions included. A new feature or a visible change starts from its design, not from a spec: with no design, the design is made first and the owner approves it. The spec adds only what a design cannot show (money rules, data, permissions, limits), and where the two disagree about a screen, the spec is corrected. This file is the one definition. `/graph`, `/ship-ticket`, `/ship-design`, the `kit:builder` and `kit:tester` agents and the run contracts point here and add nothing that weakens it.

## No placeholders, ever

No placeholder screen, stand-in tab, "coming soon", sample picture, lorem text, grey box, temporary layout or default system control, in any build at any step, not even for a day while another part is under way. Every screen is built from its design, whole, the first time. The only exception is the owner saying in words "design this one in the code"; that covers the one thing named and nothing else. A builder who has no design for something stops and asks for it. An existing placeholder that a builder meets is removed in the same pass and named in the report.

## Where the design is

The project's CLAUDE.md, or its `.claude/design-sources.md`, names the design's source and the commands that read it. A project with its own tools has them for these jobs: the value sheet (every place, size, font, color, word and tap of a screen, as text), the navigation page (how each screen opens, closes and goes back), the comparison of a picture with its design, and the ledger of what has passed. No source means no build: ask.

## The six gates

A gate without its evidence has failed, and the next one does not start. Work moves in groups of screens a person meets together, both phones in the same group, never by layers.

1. **Drawn.** List the group by code: every screen, every state (first use, empty, waiting, failing, no signal, limit, dark, Arabic, small phone, largest text), every tap and where it goes, every transition. Anything that is not drawn and has no written rule to copy stops there: it is designed first and the owner approves it. Nobody fills the gap in code: no invented control, row, sentence, default choice, icon or color.
2. **Read.** Each screen's value sheet is read in full before its first line of code, and its navigation from the design's own navigation page. No value comes from a picture, from memory or from a screen that looks similar. A value with a token uses the token. One without gets a token with the design's number.
3. **Built.** The whole group with real data, every state and every tap wired to its real screen. The screen is drawn whole, as its board shows it. When a tap leads to a screen of a later group, the control is still drawn exactly, opens nothing until that screen is built, and is listed in the report with its code; it never opens a stand-in. Its tap stays "not built" in the ledger, the owner is told which ones wait, and no release leaves with one. Shared parts are reused; a part that does not match its board is corrected in the part. The builder writes a picture test for each screen (the real views, the board's own data, the board's size, light, dark and Arabic), compiles, tells the lead in one line and goes on with the next group. **The lead, not the builder, takes the pictures, runs the comparison on them, sends one list of exact fixes per group or repairs small things, and marks the screens `built` in the ledger.** That is a request for a check in the running app, never a result.
4. **Checked by somebody else.** A `kit:tester` that did not build it, one per phone, or the lead when they wrote none of it, works from the board and the running app, not from the builder's report (next section). It alone says `passed` or `differs`.
5. **Corrected.** Every difference goes back to the builder and the same checker looks again, until none is left. "Close enough", "platform default" and "later" are not results. A difference the platform or accessibility forces is named to the owner, who decides.
6. **Shown.** The owner gets the pairs, app beside design, light, dark and Arabic, on both phones. The next group starts after the owner's yes.

## What the checker does for each screen

- Puts the running app in the state the board shows, with the board's data, and lays the picture beside the design with the comparison.
- Goes down the value sheet row by row: words exactly, order, nothing missing, **nothing extra**, places and gaps (1 point), sizes, weights and line breaks, colors in light and in dark, radii, borders, shadows, icons and their stroke, what is chosen and what is not.
- Presses everything that can be pressed. It opens what the map names, the way the map names, and Back returns to the same place. A screen that opens the wrong way fails, however right its picture is. A tap that does nothing is a difference.
- Watches the motion: records the screen, reads frames, compares with the design's motion rules. Taps twice quickly, goes back halfway, turns Reduce Motion on.
- Repeats in dark, Arabic, the small phone, the largest text.
- Asks once more, as a person who designs for a living: does this look made by hand for this work, or generated? Wrong weight, crowded rows, default controls, repeated cards, filler sentences and centered blobs are differences.
- Writes each difference as: code, what the design says, what the app shows, the picture.

## Moving between screens

- **Page:** pushed on the tab's own stack, full height, system back and edge swipe, the back word is the page before. The tab bar goes with the push and the tab stays chosen.
- **A card grows into its page** and shrinks back into its own card (iPhone: `.matchedTransitionSource` with `.navigationTransition(.zoom)`, a plain push on iOS 17; Android: `SharedTransitionLayout` with `sharedBounds`, 304 ms). A plain row slides in from the side.
- **Small sheet:** one answer, as tall as what it holds. Never a sheet over a sheet, never a page in a sheet.
- **Full screen:** one task with its own stack.
- **Tabs** fade, 150 ms, and each keeps its scroll place. Nothing slides.
- Everything that can be pressed shrinks to 97% as the finger lands and acts when it lifts. Only the springs and fades of the design's motion rules exist. One change of state starts everything; no chained timers. A tap never waits for a motion. Saved data shows at once, and nothing jumps after a page has arrived. Coming back shows the page as it was left.
- Reduce Motion turns every move into a fade.

## Progress

Progress is the ledger's count: screens passed out of screens drawn, per phone. Code written, screens built, tests passed and frames named in a report are not progress and are never given as a percentage of the app.

## Resuming

A session that finds screens in flight reads this file and the ledger first. A screen without `passed` is unproven, whatever a report says. Check it before building on it.
