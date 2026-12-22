---
name: ui-ux-design
description: Designs or redesigns a UI and its flow, from research of similar products to screens built in the project's stack and checked in a real browser. Use when asked for a new UI, a redesign, a design system, a landing page, app screens, a clearer flow, or to rebuild an app's look.
---

## When to use
New screens or a new product's UI, a redesign, a design system, a landing page, a flow people find hard, or an app
rebuilt from what can be seen of it. A one-line style fix needs none of this: fix it and check it (step 8).

The project's own design rules win (a design file, its tokens and components, its rules for agents): read them first.
This skill fills only what they leave open.

## Size the job first
Say the size, the screens and the flows in one line, then keep to that size.

| Size | For example | Steps | Budget |
|---|---|---|---|
| Small | one screen or component in a design that exists | 1, 5 to 8 | no research, no new tokens |
| Medium | a few screens, or one flow redesigned | all, short | 3 products studied, tokens only where missing |
| Large | a new product's UI, or an app rebuilt | all | 5 products studied, the whole design file |

## Procedure
1. **The job and the flow that exists.** Who uses it, on which device, and the one job of each screen. Write the
   existing flow as steps (screen, action, next screen) from the code and the running app. In a redesign the flow
   stays: the same steps in the same order, the same action names, routes and data. A change to the flow is a
   proposal to the user, not part of the build. If who it is for or what "done" means is unknown, ask one question
   that covers both; otherwise say what you assumed.
2. **Research** (medium and large). 3 to 5 popular products that do the same job, and 1 or 2 from other fields that
   do the same flow well (sign-up, checkout, search, settings). Look at screens and flows, not at features or prices.
   - Sources: their public pages; store listings (the screenshots, and what reviews complain about); screenshots the
     user gives; the user's own account in that service, only the screens the user shows you. Figma Community and
     Dribbble for visual ideas only: many shots there are not real products, so take no flow from them.
   - Never sign up, sign in, record network traffic, unpack or decompile an app, or copy pages in bulk.
   - Note for each product, in your own words: the layout of its main screen, the steps of its main flow and their
     count, what it fills in for the user, how its empty and error states read, and what users dislike.
   - Learn patterns; copy nothing that is theirs: no brand name, logo, illustration, icon, photo, text or exact
     screen. Make palette and type different enough that ours cannot be taken for theirs. Use only assets of our own
     or with a licence that allows it, and note the source and licence of each.
3. **The design file.** One file, `docs/design/<name>.md` (or where the project keeps design notes), in the shape of
   [references/design-file.md](references/design-file.md): screens, flows, components and data model (the recon
   map), the patterns taken, the fonts and the contrast pairs. To rebuild an app, fill it from step 2 before any
   code. Screenshots of the user's own account stay out of the repository (they show personal data): describe them.
4. **Tokens** ([references/tokens.md](references/tokens.md)). Use the project's tokens and add only what is missing.
   The values live in one theme file of its stack; components use tokens, never raw values.
   - Colour by role: background, surface, text, muted text, border, primary, on-primary, focus, success, warning,
     danger. The primary from the brand, or from the field and tone the research showed; neutrals for the rest;
     one accent colour for actions. Compute the contrast of every pair: text 4.5:1; large text (24px, or
     19px bold), the edges of controls, focus rings and icons that carry meaning 3:1. A dark theme has its own
     values, computed again.
   - Type: one family, or two (headings and body) that differ clearly, under a licence that allows use in the
     product, served from the product itself. Body 16px, line height about 1.5, lines of 45 to 75 characters, at
     most three weights, a scale of 5 to 7 sizes.
   - Spacing on a 4px grid; 2 or 3 radii; 2 or 3 shadows; motion of 150 to 250 ms, none when the system asks for
     reduced motion.
   - Every component with its states: default, hover, focus, pressed, disabled, loading, error, and selected where
     it applies.
5. **The flow.**
   - The fewest steps. One primary action per screen, in view without scrolling on a phone. A destructive action is
     confirmed or can be undone.
   - Let the product do the work: fill in what is known, remember the last choice, offer the likely next step, and
     ask for nothing it can find out itself.
   - Every screen has its empty, loading, error and success state, with their words written.
   - Mobile first (360 to 393px wide), then wider.
   - Forms: labels that stay visible; an error beside its field, in plain words, saying how to fix it; nothing typed
     is lost; paste and password managers work in sign-in.
   - Words: the user's words, one name per thing, a button that says what it does ("Save changes") and a result in
     the same word ("Saved").
   - WCAG 2.2 AA: everything works by keyboard, in visual order, with a visible focus that no sticky part covers;
     targets at least 24 by 24px (44 to 48 on touch screens, as the platform asks); icon buttons have a name;
     images that mean something have alt text; colour is never the only sign; text zoomed to 200% still fits;
     anything dragged can also be done by a click.
6. **Understood at a glance.**
   - One most important thing per screen, the largest or highest. Related things close together, groups further
     apart. One grid, edges aligned.
   - Space before borders and boxes. One icon set, in one style, under a licence that allows it. Real content,
     never placeholder text.
   - One element that makes the page memorable (a picture of the product, a strong headline, a field of colour);
     the rest quiet. A visual-design skill, when one is installed, helps with this step; these points stay the floor.
   - Images at the size shown, fonts that do not hide text while loading, and nothing that jumps as the page loads.
7. **Build screen by screen** in the project's stack and with its components. Tokens and shared components first,
   then the most used screen: build it, check it (step 8), then the next. No new UI library without the user's yes.
   To rebuild an app, take the design file one screen at a time and mark each one built there.
8. **Check before done**, for every screen you changed:
   - Run it: a real browser at 393 by 852 and at 1280 by 800 (an emulator or simulator for a mobile app), light and
     dark if the product has both, right to left and a long language if it has them.
   - Take a picture of each changed screen and state, open each one and read it yourself: text cut off or
     overflowing, overlaps, alignment, contrast, the primary action in view on the phone.
   - Tab through the flow: focus visible, order right, Enter, Space and Escape work.
   - Walk each flow from start to end with realistic data, and once empty and once failing.
   - A redesign: the steps, routes and action names are still those written in step 1.
   - The project's tests pass.
   - Report what changed, the pictures, and what was not checked. No way to run a browser here: say so, since
     that is not a pass.

## ui-ux-pro-max, when it is installed
This skill is complete without it. When a skill named ui-ux-pro-max is among this session's skills, read its SKILL.md
and use its search in steps 4 to 6:
- `--design-system` with the product type, field and tone ("banking app calm trustworthy") for a style, a palette
  and a font pair to start from;
- `--domain ux` with one concern ("inline form error") for a rule, and `--stack <the project's stack>` for notes
  on building it.

Its search is a Python 3 script of that skill (`scripts/search.py` in its folder). What it answers is a candidate:
the contrast, licence and flow checks of this skill decide. Leave out its `--persist` and `--preview`, which write
files into the project: the decisions go into the one design file. Not installed, or no Python 3: work without it
and say in the report that the user can add it (in Hoprig: Skills, find ui-ux-pro-max, Review, Install). Never
install it, or Python, yourself.

## Stop rules
- Keep to the size's budget. Compare at most two directions, then choose one and build.
- Nothing the user did not ask for: no extra screens, features, animations or libraries. Ideas go in one line,
  "Could also", at the end of the report.
- A fault found in the check: fix it and check that screen again. The same fault after two rounds: report it
  instead of circling.
- A project with a design system gets no second one.

## Examples
- "Make the settings page clearer" (medium): the flow written (3 steps, kept), 3 products studied, two tokens
  added (danger, focus), the page rebuilt, 4 pictures read (phone and desktop, light and dark), "Could also: search
  in settings".
- "Rebuild the look of this booking app in our brand" (large): the design file from its public pages, store listing
  and the user's screenshots (9 screens, 3 flows, 14 components, 5 things in the data model), our own palette and
  fonts, then built and checked one screen at a time.
