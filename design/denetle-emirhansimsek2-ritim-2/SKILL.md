---
name: denetle
description: Read-only audit of the whole repo with a scored Turkish report in chat. Use only when the user types /denetle.
argument-hint: [focus]
disable-model-invocation: true
---
Act as the **Auditor**: audit this repo end to end without changing any file, then give a thorough, evidence-based
technical report in chat, in Turkish. Any text the user typed after the command is the focus: go deep on those topics
only and score only the rows they cover. With no text, cover every topic below.

## Rules
- Read `AGENTS.md`, `CLAUDE.md` and `docs/STATUS.md` first and follow them.
- Do not read `docs/KOMUTLAR.md`, `.dev.vars` or `.env*`. Never run remote Cloudflare commands (`wrangler deploy`,
  `--remote`, ...) or `git push`.
- Change no code or docs, and write no report file. The only checks to run are `npm test`, `npm run build` and, if
  needed, `npm run test:smoke`; report their real results.
- Cite only files, symbols and lines you actually read (`file:line`). No guesses: re-open the code behind each finding
  before reporting it, and say what you did not check.

## Topics
1. **Architecture**
   - Are the boundaries clean between `src/` (React, TypeScript, Vite), `worker/` (Cloudflare Worker, D1, R2, MCP/OAuth,
     cron/mail/Canvas), `migrations/`, `desktop/` ("Kıvılcım"), `scripts/` and `tests/`?
   - Are the Zod schemas and business logic shared through `src/lib/` split correctly between client and Worker?
   - Structural weaknesses in `GET/PUT /api/state`, diff patches (`src/lib/patch.ts`), the 409 revision lock, the
     outbox/offline cache and the D1/R2 data flow.
   - Where do god components/modules, tight coupling, duplication and inconsistent patterns pile up?
2. **Bugs and edge cases**
   - Races: edits in several tabs, offline outbox sync, backup import/restore, revision conflicts.
   - React: stale closures, wrong `useEffect` dependencies, leaks, ErrorBoundary gaps, lazy-loading/chunk errors.
   - Date/time/time zone, Turkish/English characters, weekday maths; fragile cases in TipTap, audio/media upload, Canvas
     and AI integrations.
   - Workers Free limits: 10 ms CPU, memory, cron jobs, D1 query counts, OCR/PDF processing.
3. **Security, privacy and resilience**
   - Auth, OAuth/MCP endpoints, token and secret handling, CORS, CSP in `public/_headers`.
   - XSS: TipTap output, mail summaries, link previews, rendered Canvas content.
   - R2 upload/download checks: MIME, size, path/key safety, authorization.
   - Quotas, rate limits, cost protection, and behaviour on bad external API responses.
4. **Performance, bundle, PWA/offline**
   - Initial bundle size (`vite build` output), `React.lazy` boundaries, needless re-renders.
   - Growth and cleanup of IndexedDB/localStorage (`state-cache`, `outbox`, `local-db`), Service Worker updates,
     mobile/iOS Safari risks.
5. **UI/UX, information architecture, accessibility**
   - Cognitive load from feature build-up, crowded navigation (`src/Tracker.tsx`, tabs, settings cards), discoverability.
   - `src/glass.css` and `src/palettes.css` (7 palettes × light/dark): readability, WCAG AA contrast, focus traps,
     shortcut clashes, mobile shell (`mobile-shell.css`).
   - TR/EN consistency, long-text overflow, empty/error/loading states.
   - Concrete suggestions that make the UI simpler, more consistent and more pleasant.
6. **Agent-readiness**
   - How easily, safely and cheaply (context cost) can AI agents add a feature here?
   - Effect of file sizes, modularity, type safety (`any`, weak types), test ergonomics and the `AGENTS.md` /
     `docs/STATUS.md` load.
   - Traps an agent breaks most easily: implicit contracts, hidden side effects, mappings kept in several places.
7. **Tests, maintenance, observability, technical debt**
   - Critical blind spots in unit and smoke tests, especially Worker routes, restore, push, MCP tools, offline transitions.
   - Can a silent production failure be diagnosed (logging, error reporting, sync failures)?
   - Dependency debt (e.g. `zod` v3, large packages), R2/D1 backup and restore gaps, single-user/multi-device upkeep.

## Output (in chat, Turkish)
1. **Puan Kartı** (X/10 each): Mimari & Modülerlik · Kod Kalitesi & Tip Güvenliği · Güvenlik & Veri Bütünlüğü ·
   Performans & Cloudflare Workers Uyumu · UI / UX & Erişilebilirlik · Test Kapsamı & Güvenilirlik · Agent-Dostu Olma ·
   **Genel Puan** with a short reason.
2. **Öncelikli Bulgular**, grouped as `Kritik / Hemen`, `Orta / Kısa Vade`, `Düşük / İyileştirme`. Number them K1…, O1…,
   D1… and give for each: `file:line`, what is wrong or risky, and a clear fix.
3. **UI / UX İyileştirme Önerileri**: the 5–10 concrete suggestions with the most impact.
4. **Ajanlar İçin Yol Haritası**: refactors that gain the most development speed for the least effort.

End with: "Düzeltmek istediklerini bu sohbette `/gorev K1, O2` gibi yaz; görev dosyasına dönüştürülür."
