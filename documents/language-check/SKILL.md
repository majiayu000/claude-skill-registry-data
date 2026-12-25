---
name: language-check
description: Check every language Flowplan already speaks for texts that are still missing, untranslated (still German or English), stale or broken – web app catalogues, server texts, iOS/Android app, desktop app, store listings, website, docs, Discord bot and the other services – and report the gaps per repository and language; fixes only after the maintainer's OK. Use when the user types /language-check or asks "ist alles übersetzt?", "fehlen irgendwo Übersetzungen?".
---

# /language-check – are all existing languages complete everywhere?

The maintainer is Yannic Schuller. Talk to him in **German**. Optional argument: a language (`/language-check fr`) or a repository (`/language-check flowplan-app`). Without one: every language in every repository. Adding a **new** language is `/language`, not this skill.

This skill **finds** gaps; it changes nothing until Yannic has chosen what to fix.

## 1. Which languages, where

Don't trust a hard-coded list; read it from the code each run:

- Web app: `flowplan/lib/i18n.ts` (`LANGUAGES`/`LOCALES`) and `flowplan/locales/*.json`.
- App: `flowplan-app/app.config.ts` (`locales`, `CFBundleLocalizations`), `flowplan-app/locales/`.
- Desktop: `flowplan-desktop/strings.js`, `flowplan-desktop/locales/`.
- Store: `flowplan-app/store/app-store/<locale>/`, `store/google-play/<locale>/`.
- Website: `flowplan-website/locales/`, its language switch.
- Docs: `docs/content/docs/` of `flowplan` (DE), `en/`, any other language folder (e.g. `fr/`).
- Services: `flowplan-discord-bot/src/translations.js` and `language.js`, `flowplan-ask`, `flowplan-vote`, `flowplan-translate`, `flowplan-billing`, `flowplan-marketplace`, `flowplan-admin`, `flowplan-status` (their `t(de, en)` texts and locale files).
- The tool's own list: `flowplan-translate/components.json` (which catalogue is translated into which language).

Write down the language × repository matrix first: which language each repository should support. Record "doesn't support it on purpose" separately from "is missing it".

## 2. Run the existing checks first

Each repository's own checks are the ground truth; run them before searching by hand (with `export PATH=/opt/node24/bin:$PATH` for the server, Node 22 for app/desktop):

- `flowplan`: `npm run i18n -- --check` (catalogue coverage), `npm run feature-catalog -- --check`, `npm run help-docs` against the docs (stale result = out of date), the i18n tests (`tests/i18n*.test.ts`).
- `flowplan-app`, `flowplan-desktop`: `npm test` (string tables, store limits).
- `flowplan-website`, `flowplan-docs`, services: `npm test` / their CI's i18n step, if they have one.

## 3. Then search for what the checks don't see

The checks only compare keys. Also look for these, using a subagent per repository (Explore, "very thorough") when there are many:

1. **Missing keys:** a key in the source catalogue that is missing in a target catalogue, or `t(de, en)` pairs with no entry in a catalogue.
2. **Untranslated values:** a target value identical to the German or English source (ignore product names, code, units, short words that really are the same such as "OK", "Mermaid"); German words in an English/French/… catalogue, English left in a German UI.
3. **Hard-coded texts:** visible strings in components that bypass `t()` (JSX text, `aria-label`, `title`, `placeholder`, toasts, `alert`, e-mail and push texts, server error messages without `lib/i18n-errors.ts`). Grep for capitalised string literals in `components/`, `app/`, `lib/` outside the catalogues.
4. **Locale unions too narrow:** types like `"de" | "en"` or `"de" | "en" | "fr"` in code that should know every language (e-mails, push, release notes "Neu in Flowplan", calendar export, PDF export, OCR, templates `lib/template-catalog*.ts`, feature-block texts `lib/feature-block-texts.ts`, the feature assistant's catalogue).
5. **Placeholders:** `{0}`, `{name}`, `%s`, HTML/Markdown markers that differ between source and translation.
6. **Stale translations:** the source text changed after the translation (git log on the key's source vs. the target file), e.g. a renamed feature still under its old name in one language.
7. **Native and store parts:** iOS/Android permission texts, widgets, Live Activities, Shortcuts/App Intents, Android notification channels, store descriptions, release notes and keywords per store locale; the desktop's menus, tray and dialogs.
8. **Docs:** a page in DE without its EN counterpart (or the reverse), sections present in one language only (compare headings), `{since=…}` markers present in one language only, help docs in the app (`npm run help-docs`) behind the docs.
9. **Website:** pages, meta titles/descriptions, Open Graph images, `/brand` texts, the configurator's questions and blocks, `llms.txt`, comparison pages – in every website language.
10. **Discord bot and services:** commands, buttons, embeds, FAQ (`content/faq.json`), onboarding and panels in every language the bot offers.

Judge translations by what a user sees, not taste: wrong meaning, wrong platform term (Apple/Google/Microsoft wording), "Sie" instead of "du" in German, inconsistent names for the same feature within one language.

## 4. Report, then ask

One short German table per repository: language, what is missing or wrong (count plus 3–5 examples with `file:line` or key), severity (visible in the UI / store / only internal), proposed fix. Add a coverage line per language (e.g. "fr: Web 100 %, App 97 % (12 Keys), Store fehlt Release-Notes 1.3.0").

Then **one** `AskUserQuestion` round (multiSelect, recommended option first): which gaps to fix now. For new texts the translations follow `/language`'s rules (natural wording, official platform terms, placeholders untouched).

## 5. Fix what he chose

- One subagent per repository in its own worktree (create it by hand: `git worktree add -q -b <name> .claude/worktrees/<name> origin/main`, then give the agent the explicit path). Brief: the gap list, the language rules, the repository's checks, "commit, don't push".
- Merge, run every touched repository's checks, then `/ship` (docs together with the server; app store texts go out with the next `/app-release`).
- Commit subject: `Language check: <languages> – <what>` (the next run uses `git log --grep "Language check:"` to see what was done last time).

## 6. Report (German, short)

Per language: what was fixed, what stays open and why, coverage before → after, runs and their result.

## Rules

- Change nothing before Yannic's choice; source texts (German) only with a reason.
- Legal pages (website, billing) are never changed without his OK.
- No secrets, no machine-translated text pasted unchecked: read every new translation against the source.
