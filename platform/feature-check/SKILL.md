---
name: feature-check
description: Compare Flowplan's features across every repository and surface – server (feature blocks, switches, release notes), docs (DE/EN pages, version markers, help docs in the app), website (configurator, /neu, /brand, comparison pages, llms.txt, feature images), Frag Flo (flowplan-ask's vendored catalogue), Discord bot (FAQ, onboarding), apps, desktop, README, admin and marketplace – and report every feature that is missing, stale or described differently somewhere. Fixes only after the maintainer's OK. Use when the user types /feature-check or asks "ist überall alles drin?", "fehlt irgendwo ein Feature?".
---

# /feature-check – every feature everywhere it belongs

The maintainer is Yannic Schuller. Talk to him in **German**. Optional argument: a feature or block id (`/feature-check chat`), a repository (`/feature-check flowplan-website`) or `since <version>` (only features added since that release). Without one: everything.

The goal is to catch, before a user does, things like: the website's configurator not asking about a new feature, a feature without a docs page, Frag Flo not knowing a feature, the Discord FAQ describing an old behaviour, a block without its feature image.

This skill **finds** gaps; it changes nothing until Yannic has chosen what to fix.

## 1. Build the feature list (the source of truth)

From the **server** (`/home/user/flowplan`, `git fetch` and look at `origin/main`):

- Feature blocks: `lib/feature-blocks.ts`, `lib/feature-block-texts.ts`, `lib/feature-levels.ts`, `lib/feature-modules*.ts` (switches per instance/workspace/person), the assistant's catalogue `lib/feature-assistant/` and the generated `feature-catalog.json` (`npm run feature-catalog -- --check`).
- What shipped: `release-notes/*.json` (`features`, `improvements`, with `issues`) since the last run or the given version, `CHANGELOG.md`, and `git log <last tag>..origin/main` for what is on main but not released yet (mark those "beta").
- Settings and environment variables: the settings search entries, `lib/config*`, `.env.example`, Helm `values.yaml`.
- Feature images: `lib/feature-media.ts` (`FEATURE_MEDIA`, `MEDIA_PENDING`) and `scripts/feature-media/check.ts`.

Write one row per feature (block id or a short name + the issue number): released in / beta, switchable yes/no, platforms (web, iOS, Android, desktop).

## 2. Where each feature must show up

Check every row against every surface that applies. Use one Explore subagent per repository ("very thorough"), each with the feature list and the surface list for its repository; ask them for a table feature × place: present / missing / stale (with `file:line`).

| Surface | Where | Belongs there when |
|---|---|---|
| Docs | `flowplan`: `docs/content/docs/*.md` (DE), `en/` (EN), other language folders; `{since=…}` markers; `docs/content/reference.json`; nav groups in flowplan-docs `lib/docs.ts` (the site) | every user-visible feature and every setting/env var; markers on new sections |
| Help docs in the app | `flowplan`: `npm run help-docs` result committed | after every docs change |
| Feature assistant (server) | `lib/feature-assistant/` questions and rules | every switchable block |
| Website configurator | `flowplan-website/lib/configurator/` (`feature-catalog.json`, `vendor.json`, `catalog.ts`, `compose.ts`), its questions | every switchable block; the vendored catalogue equal to the server's (`vendor-check.ts`) |
| Website pages | `/neu`, start page, `/brand` (`lib/brand.ts`), `lib/alternatives.ts` and the comparison pages, `/preise`/`/pricing` (hosted), `/teams…`, `/studium…`, `llms.txt`, `public/features/` images | headline features; comparisons stay factual |
| Frag Flo | `flowplan-ask/vendor/feature-catalog.json` (`npm run feature-catalog` there), its fixed prompt `lib/prompt.ts`; the docs it reads | every block; the vendored catalogue current |
| Discord bot | `flowplan-discord-bot/content/faq.json`, `src/onboarding.js`, `teamGuide.js`, `panels.js`, `docsSearch.js` | FAQ answers that name a feature or a limit |
| README | `flowplan/README.md`, `README.de.md` (features list, comparison table, screenshots) | headline features, comparison table |
| Apps | `flowplan-app` (screens, widgets, share extension, store descriptions `store/**`), `flowplan-desktop` (menus, capture, calls) | features the apps support; store texts naming them |
| Admin | `flowplan-admin` (switches, monitoring, plan editor) | instance-level switches and limits |
| Hosted / billing | `flowplan-billing` plans, `flowplan-website` pricing, the hosted docs page `hosted.md` | features that differ between hosted and self-hosted |
| Marketplace, vote, translate | `flowplan-marketplace` (templates/packages per feature), `flowplan-vote`, `flowplan-translate/components.json` (new catalogues) | when the feature brings templates, images or a new string catalogue |
| Install packages | `flowplan_ynh`, `CasaOS-AppStore`, Helm chart, compose files | new env vars, ports or services a feature needs (e.g. TURN, LiveKit) |

Also check **consistency**: the same feature named differently across surfaces, a limit or default that differs (e.g. "up to 10 people" on the website, 12 in the code), a feature described as hosted-only or self-hosted-only wrongly, screenshots or feature images showing an old UI.

## 3. Report, then ask

A short German matrix, most important first: feature (id, issue) × surfaces with ✓ / ✗ / ⚠ (stale), and under it one line per gap: where, what is missing, proposed fix, size (small / medium). Group by repository so fixes can run in parallel. Mention gaps that are fine on purpose (e.g. an admin-only switch not on the website) once as "bewusst nicht".

Then **one** `AskUserQuestion` round (multiSelect, recommended first, max 4 questions): which gaps to fix now; for anything with a wording or positioning decision (website, comparisons, hosted pricing) ask how.

## 4. Fix what he chose

- One subagent per repository in its own worktree (create it by hand: `git worktree add -q -b <name> .claude/worktrees/<name> origin/main`, give the agent the explicit path; never rely on automatic isolation for another repository). Brief: the gap list, the repository's rules (its CLAUDE.md/AGENTS.md), its checks, "commit, don't push".
- Vendored catalogues are regenerated with their scripts, never edited by hand (`npm run feature-catalog` in flowplan-ask, the website's vendor step).
- Docs: in `docs/` of `flowplan`, DE and EN, version markers for the next server release, then `npm run help-docs` and commit both with the code change. The site deploys from flowplan-docs by itself.
- Merge, run every touched repository's checks, then `/ship`. Website changes go to `beta` first when Yannic wants a preview; flowplan-ask's main deploys live, so push it there only with the release when it describes unreleased features.
- Commit subject: `Feature check: <feature or area> – <what>` (the next run uses `git log --grep "Feature check:"` in each repository to find the last run).

## 5. Report (German, short)

What was fixed per repository, what stays open (and why), what is "bewusst nicht", runs and their results, and anything Yannic does by hand (Discord FAQ entries edited in the bot's state, store texts with the next app release).

## Rules

- Change nothing before Yannic's choice.
- Legal pages and hosted prices only with his OK; comparisons stay factual and defensible.
- Never put an unreleased feature on the live website or in the live Frag Flo; mark it beta or wait for the release.
- No secrets, no personal data in any text or example.
