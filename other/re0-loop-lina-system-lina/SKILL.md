---
name: re0-loop
description: "Run repeated cycles of build, QA, re0-memo and re0-work while preserving learning and letting code die. Use for long agentic projects where progress must be measured by quality-cleared templates, reusable modules, and eliminated anti-patterns rather than hours spent or features accumulated."
---
Run a long project through repeated laps of the coil cycle so learning compounds and code is free to die.

## Goal & Workflow
Measure progress only by quality-cleared templates, reusable modules, and eliminated anti-patterns (never hours, files, panels, or features). Cycle: `FRAME -> BUILD -> DRIVE -> RE0-MEMO -> HATE -> RE0-WORK -> BUILD AGAIN`.
1. **Frame:** write thesis and quality gates.
2. **Build:** build one complete vertical slice.
3. **Drive:** drive through its real surface (browser for web, HTTP for API, UI automation for desktop, CLI only for data-shaped artifacts) and capture evidence.
4. **Memo:** run the **re0-memo** skill to extract lessons, anti-patterns, and next-cycle gates.
5. **Decide:** choose and state `keep`, `iterate`, or `re0-work` (run the **re0-work** skill on restart, or `"nba"` when unclear).
6. **Kill the plan:** attack the next plan with the project's adversarial review skill (if user-invoked like `hate`, tell the person to run it; never call it yourself).
7. **Version:** label only gate-cleared templates/modules; start next lap from survivors.

## Rules & Verification
- Tests support but never replace real-surface proof; don't widen scope before core loop clears; generated variety != structural variety; preserve negative corpus; restarting with lessons counts as progress. Add new human requests to the live plan at once and include all open requests in compaction/handoff summaries. Stop and gather external truth (real drive, user reaction, outside data) if a lap produces only self-evidence. Call only the model-invoked **re0-memo**, **re0-work** and **nba** skills (never user-invoked skills).
- Confirm per lap: real surface driven + evidence captured; `re0-memo` names >=1 actionable lesson/anti-pattern/gate; explicit `keep`/`iterate`/`re0-work` decision; version labels only on cleared templates/modules.
