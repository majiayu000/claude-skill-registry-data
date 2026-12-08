---
name: ui-cutover
description: >
  The UI cutover (epic #6440): the whole app is being rebuilt in a new look in a fenced new tree and
  switched over in one move. Says where the new look is defined (the reference boards), what the fence
  allows, which stage the work is in and how to tell what's done, and why legacy UI is frozen. Use when
  building or changing any UI, touching theme tokens, chapter colours or brand assets, working in
  apps/web/frapp or apps/mobile/frapp, or editing anything under spec/ui/.
---

# The UI cutover

Since 2026-12-01 the whole app (web, phone, desktop) is being rebuilt in a new look, on `main`, in a
fenced new tree, and switched over for everyone in one flip PR. Members on staging never see a
half-old, half-new app: until the flip, only Paul and the testers on the allowlist see the new app,
through a preview switch. The tracker is the epic
[#6440](https://github.com/frapplive/Frapp/issues/6440); this skill is deleted with the legacy UI at
Stage 5.

## Where the truth is

1. **The look:** the picked boards in `spec/ui/reference/`, read with the rulings in
   `spec/ui/reference/MANIFEST.md` (which beat the boards they postdate). A board marked context is read,
   never built; a board not exported is never built.
   [`spec/ui/README.md` § Precedence](../../../spec/ui/README.md) has the full order.
2. **The principles and rulings:** [`ui-development`](../ui-development/SKILL.md), its
   [`principles.md`](../ui-development/principles.md) and [`rulebook.md`](../ui-development/rulebook.md),
   and the self-review in [`review-checklist.md`](../ui-development/review-checklist.md).
3. **The new design system:** the tokens
   ([`tokens.md`](../../../spec/ui/design-system/tokens.md), values in `packages/theme/src/tokens.ts`)
   and the components ([`frapp-ui.md`](../../../spec/ui/design-system/frapp-ui.md), code in
   `apps/web/frapp/ui/` and `apps/mobile/frapp/ui/`, each landing with its Stage 1 brief, #6445 and
   #6446). The code holds every value; the two pages hold
   what each thing is for and its rules. `foundations.md` and `components.md` in the same folder are
   the legacy design system's and bind legacy code only.
4. **Behaviour:** [`spec/behavior/`](../../../spec/behavior/README.md) and the API. A board that needs
   behaviour the API doesn't have goes to the cutover's backend brief (B0) before anything is invented.
5. **Your brief:** each sub-issue of the epic is one brief with its acceptance criteria as a checklist,
   and the epic's body opens with "Read this first", which every cutover agent reads.

Paul's concept canvases are his private artifacts; nothing an agent needs is only there.

## The fence

- New UI lives only in the new tree: web `apps/web/frapp/`, phone `apps/mobile/frapp/`, each with its own
  routes. The exact paths, the route prefix, the preview switch and how the flip moves routes are in
  `spec/ui/cutover.md` (written by [#6443](https://github.com/frapplive/Frapp/issues/6443)).
- The new tree never imports legacy UI and draws from its own tokens only. The flip can then delete
  legacy whole, and the new look can't drift one unnamed value at a time, which is how the old one came
  apart. CI holds it with three checks (imports, the token lint, the new tree's CSS). What each one
  catches, and what it leaves to review, is stated once, in
  [`spec/ui/cutover.md` § The fence](../../../spec/ui/cutover.md#the-fence): read it before importing
  anything from outside the new tree or writing a value by hand.
- Something the new tree needs that only legacy has (a helper buried in a component) moves to a shared
  package in the PR that needs it; it is never imported across the fence.

## Legacy is frozen

From Stage 1, legacy UI gets bug fixes only (Paul, 2026-11-30). A new UI idea, a polish pass or a
redesign goes into the new tree, for the screen's family, not onto the legacy screen. Legacy specs
(`spec/ui/mobile/`, `spec/ui/web-dashboard/`, and the pages of `spec/ui/design-system/` under a legacy
banner) bind legacy code only. Each says at its top what the sweep deletes and what it keeps.

## Stages, and how to tell what's done

| Stage | Delivers | Gate |
| --- | --- | --- |
| 0 Ground | The reference boards and manifest; principles and rulebook; the fence; the preview switch | Paul sees an empty new shell on staging with the switch on |
| 1 Foundation | New tokens (no Signet), the accent engine renamed, web and phone components and galleries, the shell on web, phone and desktop, the design-system spec rewritten | Paul's one look at both galleries |
| 2 Pilot | Messages and chat, and the lessons written into later briefs | Acceptance criteria |
| 3 Families | Calendar with events, tasks and attendance; meetings; Resources; Directory and Profile; Frapp Intelligence; Settings; Recruitment; then the screens no board draws, after one sheet Paul looks at | Paul walks the app with the switch on |
| B0 Backend | The additive API changes the picks need | Tests and the shipped-builds contract check |
| 4 Onboarding | The house of rooms, every flow, the emails | Every flow plays end to end on staging |
| 5 Flip, sweep | One flip PR with redirects, then the sweep PR that deletes every legacy file, the Signet name and every removed feature ([the sequence](../../../spec/ui/cutover.md#how-the-flip-moves-routes)) | Paul's go on a decision card |

The epic is the only status record: no status files, no tables in docs. A brief is done when its
sub-issue's checkboxes are ticked in the issue and the issue is closed by its merged PR; a stage is done
when every sub-issue in it is closed and its gate line is true. Read the epic's sub-issues
(`gh api repos/frapplive/Frapp/issues/6440/sub_issues`) to see where things stand before starting.

## Pilot lessons

Written 2026-12-06 from the Messages pilot ([#6450](https://github.com/frapplive/Frapp/issues/6450):
web step 3, phone steps 4a to 4i-a in [#6851](https://github.com/frapplive/Frapp/issues/6851)).
Later pilot lessons are added here, not to a new file. The ones that apply to a Stage 3 family are
also posted as a dated comment on its brief (#6451 to #6458).

**What the briefs got wrong.**
- Steps were sized by board, not by diff. Most phone steps landed at 1,400 to 2,700 changed lines
  and several split mid-build: 4b into 4b2 (#6998, #7085), 4d into 4d2 (#7044, #7061), 4e into 4e2
  (#6992, #7067), 4g into 4g2 and 4g3 (#7040, #7093, #7090), 4i into 4i-a (#7063).
- They assumed things that weren't true: web drawing density and backgrounds (4a became 4a to 4a4,
  #6961, #6976), Forward sending through the outbox (#7063), officers' edits that web doesn't have
  (#7061), and helpers or options that didn't exist (#7067, #7085, #7016).
- The phone briefs didn't name the web file each step mirrors. Design was corrected after builds had
  started: the GIF sheet became web's Search | Favorites (#7040), Forward moved into the sheet's main
  group (#7063), and a chevron after the title replaced the board's Members symbol (#7044, recorded
  in `spec/ui/reference/MANIFEST.md`). Comparable apps were named before a Mobbin check, then
  corrected (#7040, #7044).
- "Keep web and `@repo` untouched" left copies behind as follow-ups (#7013, #7039, #7041, #7060,
  #7062, #7065) instead of consolidating them as
  [the tech debt protocol](../../../AGENTS.md#tech-debt-protocol) asks.

**What the kit was missing.** The pilot added, on the phone: `Sheet`'s `height` (fit, short, tall;
#6998), `MenuSheet`'s `title` and `Switch` (#7061), `Menu`'s `side` (#7040), `Header`'s `titleCue`
(#7044), the card frame in `frapp/ui/message-card.tsx` (#7016), the composer's `target` strip above
the field (#7063), and the `timing.sheetSettle` token (#7085). It added `@repo/chat-core`'s
`composer-target`, `message-menu`, `gif-layout` and `first-message`, and `@repo/hooks`'
`channel-notification-level`, `use-channel-member-groups`, `chapter-gates` and `create-drafts`, and
grew existing modules in both. The packages' own folders are the inventory to check before adding a
primitive ([`ui-development` § Data layer for UI](../ui-development/SKILL.md#data-layer-for-ui)).

**Traps that cost a fix round.**
- Legacy hooks and types can't cross the fence (`use-composer-staging`, `revealFor`, the
  `@repo/theme` paints; #7085, #6976). Mirror web's new-tree code, or move the helper to
  `@repo/chat-core` or `@repo/hooks` (`@repo/hooks` doesn't depend on chat-core, #7016).
- A hook moved into `@repo/hooks` escapes specs that mock the barrel: mock it at its own path
  (`@repo/hooks/use-chat`, #6992) and rerun mobile `lib/chat` too.
- A fixture's calendar day can change in `mobile-tests-tokyo` (#7061 merged red; fixed in #7070).
  How to build dates in specs: [`testing` § CI parity checklist](../testing/SKILL.md#ci-parity-checklist).
  `@repo/chat-core` date specs run through its own `npm test`, which sets the time zone.
- New modules go in the `@repo/hooks` and `@repo/validation` barrels in sorted order
  ([`ui-development` § Data layer for UI](../ui-development/SKILL.md#data-layer-for-ui)).
- Steps built in parallel on `composer.tsx` and `channel-screen.tsx` re-conflicted after every merge
  (#6998, #7015, #7016). Stacking has its own rules, including the subscription a retargeted PR
  needs: [`AGENTS.md` § Stacked pull requests](../../../AGENTS.md#stacked-pull-requests).
- #6961's "Fixes #6851" closed the phone epic mid-pilot; give each step its own issue and follow
  [`github-pm.md`'s closing-keyword rule](../../../docs/ci-cd/github-pm.md).
- No pilot PR ran on a device (Expo Go needs one), so each still owes a device walkthrough.

**What to do differently in Stage 3.**
- Name the web file each phone screen mirrors, and match its structure, words and order.
- Size a step by its expected diff and split it before building when it would pass the limit in
  [`AGENTS.md` § Stacked pull requests](../../../AGENTS.md#stacked-pull-requests).
- Stack PRs that touch one screen instead of building them in parallel on `main`.
- Do the Mobbin check before the plan, cite the screens, and put open design calls in the plan's
  questions.
- Give each step its own issue before it's built (phone Forward had none until #7028).
- Consolidate a web and phone copy in the PR that makes it, when it's small.

## Cutover deletes what it replaces

When the new tree takes over at the flip, everything legacy goes: a screen's route in the flip PR
itself, and its components, tokens and spec in the sweep PR right after. Which PR removes what, and
the order the preview table is dropped in, is
[`spec/ui/cutover.md` § How the flip moves routes](../../../spec/ui/cutover.md#how-the-flip-moves-routes),
the one place that sequence is written; nothing keeps two live implementations of one job past it.
Outside the cutover the same holds for any rebuild: delete the superseded code in the same change,
unless a flag mid-rollout or a documented migration window is the stated reason to keep both. Confirm
real consumers before extending anything, and keep one token set per tree: no second spelling of a value
the tree's tokens already name
([`AGENTS.md` § Tech debt protocol](../../../AGENTS.md#tech-debt-protocol)).

## Naming

The product is **Frapp**, and everything a member sees says Frapp
([ADR-25](../../../spec/architecture/adr/adr-25.md),
[`brand-identity.md` § 1](../../../spec/ui/brand-identity.md#1-identity)). "Signet" was the legacy
design system's internal name: it never appears on screen, the new tree doesn't use it in names, and
Stage 5 removes it from the code. FIJI chapters never see Greek letters.

## The landing

The marketing site is not part of the cutover's fence. It keeps its own boards in
[`spec/ui/landing/reference/`](../../../spec/ui/landing/reference/README.md), which bind `apps/landing`,
and [`spec/ui/landing/README.md`](../../../spec/ui/landing/README.md) carries its decisions.
