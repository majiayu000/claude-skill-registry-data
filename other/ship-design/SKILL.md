---
name: ship-design
description: "Turn a design into shipped, working code on every platform the project ships: a new screen, a redesign or a feature, from any design source (Figma, Pencil, a design artifact made in Claude, an HTML prototype, Sketch, Penpot or exported files). Use for \"implement this design\", \"make it match the design\", a design link or frame ids, even a small visual tweak. Delivers the finished feature, not a plan."
argument-hint: "<design link or frame ids>"
---

# Ship a design

In: the frames of one design. Out: the finished feature on every platform, matching the design, on real data, reviewed and seen running. A design shows one moment; most defects come from guessing what it cannot show: the data, what writes it, other states, languages and platforms.

## Where things live

The skill comes with the kit, in `${CLAUDE_SKILL_DIR}` (this file and `references/design-sources.md`), and serves every project. Each project keeps `.claude/ship-design/profile.md` with the values below, and `runs/<design-slug>/` beside it for screenshots and comparisons (keep `runs/` out of git).

On the first run in a project, create the profile: propose every value from the repository (the design links in its docs and tickets, the token files, the build and test commands in the README or the Makefile), ask the owner to confirm them in one message, and save it. A project that needs more than the profile can say writes it in its CLAUDE.md, which outranks this skill. A project with its own `.claude/skills/ship-design/` is shadowed by this personal copy of the same name: rename one of the two.

## The project profile (`.claude/ship-design/profile.md`)

- `<DESIGN-SOURCE>`: the design tool and file or link, and the reader this session uses for it (an MCP server, a connector, the files of a prototype, or an export). `references/design-sources.md` says how to read each kind; read only the section for this one.
- `<DESIGN-TOKENS>`: where the design-system tokens and shared components live, per platform.
- `<PLATFORMS>`: the apps that ship together.
- `<LANGUAGES>`: the languages the product ships in, and its string files.
- `<BUILD-COMMAND>`: the debug build per platform.
- `<TEST-COMMAND>`: the tests per platform.
- `<EVIDENCE-FOLDER>`: where screenshots and comparisons go; `.claude/ship-design/runs/<design-slug>/` unless the project names another.

## Phases, in this order

1. Anchor the source
2. Read the code that exists
3. Get current
4. Extract the design
5. Diff and decide
6. Assets and strings
7. One plan, then wait for a go
8. Build completely
9. Wire what the design does not show
10. Review
11. Verify against the design

## Rules

1. Ship the whole thing: no stub, sample data, TODO or quietly dropped part. Raise a worry and ask; never skip.
2. The design source is the only authority for visuals: read every color, size, spacing, radius, duration and string from it through its reader, never from a screenshot or a guess. When the only thing given is a picture, ask for the source first; with none, every value in the phase 4 table is marked estimated and needs the owner's go before phase 7.
3. Build no screen, state or control the design does not contain; ask about the gap.
4. One plan covers every platform; a session that builds one leaves a written handoff.
5. Edit nothing before the plan has a go; after it, build all of it without asking again.
6. Work inline: device tests go to the `kit:tester` agent, a large change also gets a `kit:reviewer` check, and only the owner starts a `/graph` run.

Done means: it matches the design and was seen running on each platform built, every state ships on real data, every path that touches the data has a decision, strings exist in all `<LANGUAGES>`, tests pass and review findings are fixed.

## 1. Anchor the source

Do: confirm this session can read `<DESIGN-SOURCE>`: its reader is connected and signed in, or its files are on disk. If not, stop and say what needs connecting. Resolve each link or frame id to its name. Decide new or rewrite; a rewrite changes the shipped screen, view model, tests and strings, never adds a sibling. Name the platforms this session builds.
Proof: the frame list, confirmed by the user.
Why: a wrong frame or a silent sibling screen wastes everything after it.

## 2. Read the code that exists

Do: before the design, read the screens and components that already render this shape, the view model and data layer behind them, the money, date and formatting helpers they call, the states they handle, and whatever else reads or writes this data.
Proof: a written current contract.
Why: phase 5 diffs the design against it, and helpers are shared on purpose.

## 3. Get current

Do: read platform and library versions from the dependency manifests, not memory, and fetch current documentation for any non-trivial API. Take platform guidance for behaviour (touch targets, gestures, text scaling, screen readers), never for looks. Look for deprecated APIs in the area.
Proof: the APIs and versions you build against.
Why: an API written from memory is how deprecated code ships.

## 4. Extract the design

Do: read the source's structured values through its reader, as `references/design-sources.md` says for this kind: the node tree, or the HTML and CSS, with variables, styles and components resolved. Per frame, record layout, gap, padding, sizing, fills per theme, strokes, radii, shadows, font family, size, weight and line height, text, icons and motion. Read the design's spec notes first; use a screenshot only to check your reading.
Proof: a value table per frame.
Why: a screenshot cannot tell 12 from 13.

## 5. Diff and decide

Do: set phase 2 beside phase 4 and decide every difference.

| Difference | Decision |
|---|---|
| Matches a component | Reuse it |
| A variant of one | Extend it; never a second component with the same job |
| A value with no token | Add the token in `<DESIGN-TOKENS>` first |
| A value derived differently | Change the helper, so every caller moves |
| Nothing behind it in code | New work, in the plan |

When the product has plans or limits, decide gating even if the design shows no lock, and enforce it at the action, not only on screen.
Proof: the decision table.
Why: near-copies and inline formatting are where drift starts.

## 6. Assets and strings

Do: export every icon and illustration from the design source with its own export, never redrawn or swapped for a system icon, into every platform under matching names. Write every visible string in all `<LANGUAGES>`, each for its reader rather than word for word, with the same placeholders.
Proof: assets and string keys present on every platform.
Why: then nobody improvises an icon or a hardcoded string mid-build.

## 7. One plan, then wait for a go

Do: one plan for every platform: files in dependency order (tokens, components, screen, view model, data, wiring, tests); reused, extended or new; helper changes; APIs and versions; gating; the phase 9 rows; tests; what lands now and what is handed off. Show it and stop. Say a concern in one sentence; scaling down is the user's call.
Proof: the user's go.
Why: a plan for every platform makes a deferred half a handoff, not a hole.

## 8. Build completely

Do: tokens, then components, then screens, then wiring, one vertical slice at a time. Every visual value is a `<DESIGN-TOKENS>` token, every component reused or extended, every number from real data. Port a finished platform value for value: same order, motion, asset and string names. Write tests as you go; build often with `<BUILD-COMMAND>`.
Proof: green builds and the tests.
Why: one slice that saves real data beats five stubs.

## 9. Wire what the design does not show

Do: decide each row, even if "unchanged": every path that creates or edits this data (manual, import, automation, sync); storage, sync and backup with the same field names on every platform; the refresh signal other screens hear; active filters and scope; widgets, shortcuts, notifications, deep links, export; gating at the action; analytics in the existing naming, with no personal data.
Proof: a wiring table, a decision per row.
Why: this is where "it looks right but does not work" is caught.

## 10. One review, its fixes, then the tests once

Do: build every platform, then run `/code-review` at `high` once on the whole diff. The sides it checks for a design: correctness (boundaries, signs, rounding, money types, time zones, missing values), concurrency, completeness, architecture, tokens and parity, strings, gating, and that replaced code is deleted. Fix every finding in one batch, with its tests; one quick `/code-review high` reads the batch, and a batch of words, colors or spacing gets none. Then merge the latest base branch in and run `<TEST-COMMAND>` once; fix every failure and rerun only what failed.
Proof: findings and fixes, written down.
Why: reading your diff as a suspect's catches most of what a device catches slowly.

## 11. One hand test against the design

Do: one hand test, after the tests, by somebody who did not build the screen (the design gate: `design-gate` skill): install on a device per platform, drive the real flow to the designed state, save something. Compare a screenshot beside the frame, exported from the source at the same size: copy, order, spacing, type, color in both themes, radius, shadow, icons, motion; a screen that does not match is fixed, then reshot alone. Give the `kit:tester` agent the states: light, dark, right-to-left, empty, loading, error, offline, locked, long strings, large text. Reach each state through the debug build's door for that screen where the project has one, and take all pictures in one run (`device.py <target> play`), so the time goes into comparing.
Proof: side-by-side screenshots per state in `<EVIDENCE-FOLDER>`.
Why: "it compiles" is not done; seen running and matching is.

## Handoff when one platform is built

Write a handoff file in the repository: frames, files shipped (the port's source), phase 5 decisions, the wiring table, which strings and assets landed where, what is verified, open design questions. Name screens and rows; "port the rest" is not a handoff. Then report what was built, verified, not verified and left out, and why.
