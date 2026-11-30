---
name: website-editing
description: "Conventions for editing the TinyAssets public site (WebSite/site-react, Next.js static export on @tiny/design-system). Use for website copy, components, routes, styling, the mark and brand assets, live-data surfaces, preview, tests, or deploy. Covers the preview loop, the copy rules, the public-read boundary, the build/test/sweep pipeline, and the site deploy."
---

# Website editing

`WebSite/site-react/` is the only source for `tinyassets.io`. It is a Next.js
App Router static export that consumes `@tiny/design-system`
(`WebSite/design-system/`, tokens + base styles + components). Site source on
`main` runs `deploy-site-react.yml` (see `WebSite/DEPLOY.md`).
`confirm: deploy` rolls back. The Svelte rollback tree was retired
on 2026-09-02; do not recreate a second tree or a parity step.

## Before you edit anything

1. **Read `WebSite/PREVIEW.md`** (the preview loop) and, if you might ship,
   `WebSite/DEPLOY.md`.
2. **Know what the site is for.** One sentence the whole site serves: *an agent
   of your own in the chat bubble: a starter package of agent files that runs
   on your own engine (your provider's CLI on your subscription or key, or your
   own main agent), which you customize to build anything.* Every page has one job; the map is in
   `openspec/specs/public-website-surface/spec.md`.
3. **Tokens live in the design system.** Colour, type, spacing, and the
   vocabulary classes (`.sheet`, `.rule`, `.ledger`, `.receipt`, `.ev`,
   `.eyebrow`) come from `WebSite/design-system/src/styles/`. Edit
   `tokens.css` (canonical), run `npm run build` there, and the site picks it
   up. `DESIGN.md` there is the rules layer.
4. **The mark has one source.** `WebSite/brand/mark.py` owns the
   geometry and palette; `python WebSite/brand/render_marks.py` exports it to
   the surfaces listed in `WebSite/brand/README.md`, and `python WebSite/brand/render_og.py` renders the OG card.
   Never hand-edit an exported PNG or ICO.

Copy and tokens are reviewed in the browser (`npm run dev`), not in the diff.

## Copy rules

- **Sell outcomes, not mechanisms.** Never open with "AI-powered workflow
  engine". Lead with what your agent finishes: a merged PR, a ledger, a
  watched feed. The proof on the home page is a real receipt (PR #2728).
- **Naming.** *TinyAssets* is the platform, site, and brand. *Tiny* is the
  agent the person talks to; it speaks first person. A chatbot *relays*
  to the agent; it never "embodies" it.
- **Honest availability.** No platform model; Claude is a setup-token deposit,
  not an OAuth button; ChatGPT/Codex is one tap. Android is a pre-release APK;
  desktop builds are unsigned and from source. Say so in words.
- **Plans.** `/fine-print#plans`: same app and security, sandboxes and
  storage only, no price. Upgrade: `/app?upgrade=1`; Home and `/start` link
  there, naming no price.
- **Do not advertise** the paid market, crypto or tokens, hardware, host-run
  fleets, per-channel integration lists, the retired `Workflow` name, or
  "powered by <model>". No engagement metrics anywhere.
- **Hero** = ritual label + H1 + one lead paragraph + one primary action.
  Secondary links are quiet text.
- **Forms are never fake.** If there is no backend, use `mailto:` with real
  fields.
- **Affordance contract.** If it looks clickable it is clickable; prefer
  `<a>`/`<button>` over clickable `<div>`s.
- **Refresh labels are fixed:** `Refresh MCP` and `Refresh GitHub`.
- **No phone numbers.**

## The signed-in read boundary (tested)

Every `/mcp` request needs a connector bearer. `lib/live.ts` therefore makes
no MCP request from the public browser and returns an explicit sign-in-required
state. Public pages render only the labelled checked-in snapshot. A live read
belongs in an authenticated connector or account session, never a credential
embedded in static JavaScript. `WebSite/site-react/scripts/public-boundary.test.mjs`
and its canonical-contract sibling enforce this; extend them when you add an
authenticated live surface.

## Routes

Six public routes plus legal: `/`, `/start`, `/build`, `/commons`,
`/developers`, `/fine-print`, `/legal`, and `/account` (robots-disallowed).
Every retired route is a soft-landing alias through `app/_components/Moved.tsx`
(two-second redirect with a visible link). Nav items live in `lib/site.ts`
(`NAV`); canonical URLs in `SITE`. Adding a nav item updates desktop and the
phone drawer together.

## Done and shipped

Before declaring done: `npm test` passes, the sweep
(`WebSite/site-react/scripts/sweep.py`, 390 px and 1280 px, errs 0, warns 0, no
overflow) is clean, the screenshots were looked at,
and protected live surfaces render an explicit signed-in state while snapshots
retain their date and provenance. Reject raw placeholders such as `{}`, `[]`,
`undefined`, or epoch numbers. Refresh a stale `lib/mcp-snapshot.json` with
`node WebSite/site-react/scripts/snapshot-public.mjs`.

Ship through the normal pull-request path. A site-source merge runs
`deploy-site-react.yml`, then the canary and `deployed_sha.py` checks in
`WebSite/DEPLOY.md`.
