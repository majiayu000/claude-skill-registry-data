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
- Read `AGENTS.md`, `CLAUDE.md` and `docs/STATUS.md` first and follow them. Do not read the user-only `docs/KOMUTLAR.md` or secret files (`.env*`,
  keys).
- Change no file and write no report file. Never push, deploy, start the app, or touch the user's real profile in
  `%APPDATA%\orbit-browser`.
- The only checks to run are `npm run typecheck`, `npm test` and `npm run build` (they write only to the git-ignored `dist/`); report their real results.
- Cite only files, symbols and lines you actually read (`file:line`). No guesses: re-open the source behind each finding
  before reporting it, and say what you did not check.

## Topics
`docs/ARCHITECTURE.md` lists the invariants; check that the code really keeps them.
1. **Architecture**: main process as the only state owner, `src/shared/ipc.ts` + `types.ts` as the IPC contract, layer
   boundaries (`shared` without DOM), god modules (`browserController.ts`, `storage.ts`, `App.tsx`, `Sidebar.tsx`), duplication.
2. **Bugs and edge cases**: tab / workspace / split-view lifecycle, hibernation and history restore, fullscreen, overlays over
   `WebContentsView`, races in state broadcasts, Turkish Q shortcuts, Turkish IDN and URL parsing, bad bookmark imports.
3. **Security and privacy**: `contextIsolation` / `sandbox`, `handleSecure`, CSP in `index.html`, navigation and popup rules,
   permission prompts, `openExternal` allowlist, workspace session isolation, favicon and adblock input, Electron version.
4. **Durability**: atomic writes, `.bak` and quarantine, snapshot quotas, `sanitizeState`, flush on exit, restore and import.
5. **Performance**: startup, memory and tab sleep, broadcast batching, adblock matching, favicon and history growth, re-renders.
6. **UI/UX and accessibility**: clarity, Turkish text, contrast in all 7 palettes (light and dark), keyboard use, reduced
   motion, empty / error / loading states.
7. **Agent-readiness**: file sizes, type safety, the single test file, context cost of the docs, hidden contracts agents break.
8. **Tests, observability and technical debt**: blind spots (`viewManager`, IPC, renderer), silent failures, dependencies, CI.

## Output (in chat, Turkish)
1. **Puan Kartı** (X/10 each): Mimari, Hatalar ve Uç Durumlar, Güvenlik ve Gizlilik, Veri Dayanıklılığı,
   Performans, Arayüz ve Erişilebilirlik, Ajan Uyumu, Testler ve Teknik Borç · **Genel Puan** with a short reason.
2. **Öncelikli Bulgular**, grouped as `Kritik / Hemen`, `Orta / Kısa Vade`, `Düşük / İyileştirme`. Number them K1…, O1…,
   D1… and give for each: `file:line`, what is wrong or risky, and a clear fix.
3. **İyileştirme Önerileri**: the 5–10 concrete suggestions with the most impact.
4. **Ajanlar İçin Yol Haritası**: changes that gain the most development speed for the least effort.

End with: "Düzeltmek istediklerini bu sohbette `/gorev K1, O2` gibi yaz; görev dosyasına dönüştürülür."
