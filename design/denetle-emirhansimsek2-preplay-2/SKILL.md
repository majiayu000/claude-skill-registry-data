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
- Read `AGENTS.md`, `CLAUDE.md`, `docs/DESIGN-NOTES.md` and `README.md` first and follow them. Do not read the user-only
  `docs/KOMUTLAR.md` or secret files.
- Change no file and write no report file. Never push. This repo is public: report security problems in chat only.
- The only check to run is `tests/run_tests.ps1` (it also builds); report its real result. Never run `PrePlay.exe`,
  `install.ps1` or `uninstall.ps1`, and never kill processes.
- Cite only files, symbols and lines you actually read (`file:line`). No guesses: re-open the source behind each finding
  before reporting it, and say what you did not check.

## Topics
1. **Closing safety**: can a protected app, launcher, anti-cheat, security or system process, or an app with unsaved work
   ever be closed? Check every path against the invariants `K1`–`K5` and `O1`–`O9`; PID reuse, path matching, generic
   runtimes, elevated processes, forced-close confirmation.
2. **Restore and session data**: Win32, Store/MSIX and Squirrel relaunch, partial sessions after a crash, atomic writes and
   `.bak` recovery, corrupt or old config, duplicate or lost restores.
3. **Game Mode and Steam automation**: races between UI, tray, `--toggle`, Steam and startup; duplicate transitions, single
   instance, sleep/resume, sign-out.
4. **Architecture and code quality**: `src/ProcessManager.cs` (~1600 lines) and the `MainWindow.*` partials, coupling,
   threading and UI-thread work, handle/GDI leaks, swallowed exceptions, Win32 interop signatures.
5. **Security and privacy**: launching stored paths and arguments, registry and shortcut writes, elevation, file
   permissions, what the logs contain, install/uninstall scripts.
6. **Performance**: idle CPU and memory in the tray, process enumeration cost, timers.
7. **UI/UX and accessibility**: clarity of what will be closed, errors and retry, EN/TR strings, DPI scaling, keyboard,
   contrast, tray menu.
8. **Tests, docs and agent-readiness**: blind spots in `tests/VerifySuite.cs`, CI, README claims against the code, traps
   agents break most easily.

## Output (in chat, Turkish)
1. **Puan Kartı** (X/10 each): Kapatma Güvenliği · Geri Yükleme & Veri · Otomasyon Güvenilirliği · Mimari & Kod Kalitesi ·
   Güvenlik & Gizlilik · Performans · UI / UX & Erişilebilirlik · Test & Agent-Dostu Olma · **Genel Puan** with a short
   reason.
2. **Öncelikli Bulgular**, grouped as `Kritik / Hemen`, `Orta / Kısa Vade`, `Düşük / İyileştirme`. Number them KR1…, OR1…,
   DU1… (plain K and O are the design invariants) and give for each: `file:line`, what is wrong or risky, and a clear fix.
3. **İyileştirme Önerileri**: the 5–10 concrete suggestions with the most impact, UI/UX included.
4. **Ajanlar İçin Yol Haritası**: changes that gain the most development speed for the least effort.

End with: "Düzeltmek istediklerini bu sohbette `/gorev KR1, OR2` gibi yaz; görev dosyasına dönüştürülür."
