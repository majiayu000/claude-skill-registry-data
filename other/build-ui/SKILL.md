---
name: build-ui
description: Build, redesign, or restyle UI surfaces and components in the repository's design system and integrate them into a working product.
argument-hint: "<surface, route, or component> [--variants <n>]"
---

## Context

Design system: !`out=$(find . -maxdepth 2 -name AGENTS.md -not -path './node_modules/*' -exec grep -hiE '^(- )?design system:' {} + 2>/dev/null | head -2); d=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | head -4 | tr '\n' ' '); echo "${out:-(no pointer)} ${d:-(no DESIGN.md)}"`

UI primitives: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)components/ui/|packages/(ui|design)/src/' | sed -E 's#/[^/]+$##' | sort -u | head -5); echo "${out:-(none)}"`

## Instructions

**The one rule: build on the governing design system and its exemplars, and design what they leave open for this product's data and room.** The system is not a template to fill in. Open [examples/build.md](examples/build.md) before reporting, and check the run against [examples/rejected.md](examples/rejected.md).

### Process

1. **Locate the target** from `$ARGUMENTS` and the request. When the request covers every surface, take the inventory from `sweep-ui --report` when installed, or trace the presenters and states yourself. A screenshot, a picked DOM element, or a sketch the user pasted shows what to change; resolve it to a file and line.
2. **Resolve the governing design system.** It is the nearest `DESIGN.md` from the touched files up to the repository root, or the system the repository's `AGENTS.md` names (`Design system: <owner>/<repo>:<path>`). Then follow each `extends:` line in order: read a `skill:<name>` from that installed skill's references (only the files it lists for the platform in `skill:<name>/<platform>`, which `skill:personal-<platform>-design` is an old name for), a kit's bare name from the skills and documentation that kit ships, and an `<owner>/<repo>:<path>` from a local checkout beside this repository or through `gh api` at the default branch. Read its principles, registers, components, reject list, and the entry for this platform.
   - With no system, say so and build from the repository's nearest siblings. Offer `design-system` to write one once the user has corrected the result.
3. **Read the exemplar for every component before writing it:** the file the system's Exemplars section names, in whichever of the user's repositories it lives, and the repository's own primitive. Never ask the user for a reference these already answer.
   - Reuse the primitive. A new primitive, token, or dependency needs a stated reason: what it replaces, and why nothing in the repository or the system covers the need.
   - Follow an exemplar's composition only where the content has the same shape. A layout copied from a sibling page with different content is a defect, not consistency.
   - An outside reference the user points at goes through `mirror-reference` when installed.
4. **For a redesign, settle the structure before any styling,** because styling first leaves the redundancy in place and polished.
   - List every page, section, and command in scope with the question it answers and the data it shows. Mark each pair that answers the same question, each command shown on a surface that does not own it, and each page or tab that answers no question.
   - Present the target structure (what merges, what goes, where each command lands) for the user to approve, because deleting or merging what a person can reach is a product decision.
   - Keep every fact the surface showed. Regroup, rank, or visualize it, because a calmer surface that hides the data is a regression.
5. **When the direction is open, show variants:** a new surface, a redesign, a user unsure between options, or `--variants <n>`. Build that number, or two or three by default, behind a temporary switcher in the running app, each a different idea and named by it. Let the user pick, promote that one into the real code, and delete the rest.
6. **Build from the system,** with a token for every value that has one.
   - **Order, in a redesign:** change the shared layer before any page. Start with the tokens, then the section, row, table, and page frame components, and verify them on the busiest page. Only then change the compositions the shared layer cannot fix.
   - **Rows and cards:** every row is the system's row component and every card its card component. Extend the component when it cannot express a part, because rows composed in the page are where text edges stop lining up. Peers compared at a glance in a wide pane are cards, and a long list people scan is rows.
   - **Spacing:** the page owns its gutter, the parent owns the gap between siblings, and each surface owns its inset.
   - **Copy:** before writing a footer, hint, or row note, change the label, default, or layout so that it is not needed. Write it only when the person would act differently without it.
7. **Cover every state the surface can reach:** empty, loading in the system's own pattern, error, partial data, disabled, and permission-limited, in light and dark, at the narrowest and widest supported widths.
   - Use worst-case data: long names, unbroken strings, huge counts, a single item, non-Latin text, and a list where most rows are in the normal state, which shows which meta facts are noise.
   - A page, filter, or tab switch is not a first load. Mark the pressed choice pending and keep the last authorized result dimmed at a stable height. Then change the label, permissions, action target, and data together, and drop a late reply. On failure, restore the prior selection and URL with a retry, or commit an error for the requested destination.
   - Remove private content immediately when the account or tenant changes or access is revoked.
8. **When the product ships or plans more than one locale, build for all of them.**
   - Write each sentence as one catalog message with named values and plural branches, built from the event's fields and never from a sentence the server wrote in one language. Accessible names, placeholders, validation, toasts, and the page title go through the catalog too.
   - Add each key to every shipped locale in the same change, and report drafted translations as awaiting review.
   - Format with the active locale, but take the currency and time zone from the data or the account.
   - Isolate each name, title, or message people wrote inside a sentence (`<bdi>` or the platform's equivalent), and give a standalone one automatic direction. Keep codes, paths, and phone numbers left to right.
   - For a right to left locale, shipped or planned, set direction once at the root and confirm that portals inherit it. Mirror directional arrows, slide offsets, and swipes together with the layout, but never logos, checkmarks, media controls, or digits.
   - Render the surface at the narrowest width with the longest translation, and in a right to left locale holding mixed direction content.
9. **Assemble every contribution in one running build.** When you were assigned only one part, verify it as in step 10 and return the changes, evidence, and gaps to the owner; steps 11 and 12 belong to the owner.
   - Record each observation in these fields, and give them to each contributor, in a plan as well:

     ```
     build or revision plus fingerprint of staged, unstaged and untracked changes | route or screen | state and data | viewport or device | theme | locale when several ship | ordered actions | measurements and captures | omissions
     ```

   - An observation holds only while its inputs still match. A changed component, style, data source, or link invalidates every surface that uses it, even on the same revision. Repeat those observations, and reuse the rest with their original provenance.
10. **Verify the rendered result** with `verify-ui` when installed, or directly. Put every state of step 7 on screen; one you only read in the code is not verified. A plan says this too.
    - Report measured bounding boxes for aligned headers and controls and for block insets, during loading and after it, because an alignment judged by eye passes when it is wrong. Capture bursts during transitions to catch overlap and jumps.
    - On web, audit the populated DOM after load and after each action for shifts, wrapping, clipping, and misalignment.
    - On native, capture only the app window or the simulator by UDID, never the whole screen or an ambiguous `booted` target.
11. **Review the design** against the governing system or the sibling exemplars (`review-ui` when installed), after the rendered audit and before the final walk, even in a plan. A clean layout audit cannot make that judgment. Fix each defect at every occurrence, and recheck only what the fix affects.
12. **Walk the real task across pages yourself,** as the owner of the assembled product. Never hand this walk to the requester; separate screenshots cannot stand in for it.
    - Enter through normal navigation, carry a selection or edit into the next page, and verify that it shows the expected record and values. Return, and check the original data, focus, and state. Record the actual route, identifiers, controls, and outcome.
    - After a fix, repeat any journey it touches. If blocked, name the unverified steps and withhold completion.
13. **Report** in the shape of [examples/build.md](examples/build.md), and leave the tree uncommitted. Offer each correction the user made during the run to `design-system`'s learn mode when installed, so that the next session starts from it.
    - A plan or handoff names the owner and the evidence for each stage in order: assemble, audit, review the design, walk the integrated task, decide readiness. Separate supplied observations from pending checks.
