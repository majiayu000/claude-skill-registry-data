---
name: mikka-zero-base-ui-review
description: >-
  Zero-base UI provenance and pixel review for Mikka surfaces. Use before shipping
  UI changes, when auditing a screen against Cursor/Codex/Capy/Linear, or when
  hunting hallucinated controls, context-leaked buttons, missing core affordances,
  wrong fonts, clipping, wrapping, or alignment drift.
---

# Mikka Zero-Base UI Review

Audit any Mikka screen from **zero base**: nothing currently rendered has the right to stay until external **provenance** proves it belongs. Replace "check if anything looks broken" with exhaustive element accounting, measured DOM geometry, and real pixel inspection.

## 1. Lock One Surface Authority & Context Matrix

1. Name the exact route, viewport, theme, and state under review.
2. Assign **one primary product authority** for this surface (per `2026-11-27-1409`):
   - Chat turns, streaming status, tool rows, composer, errors → **Codex / ChatGPT**
   - PR detail (`Description / Changes / Commits / Checks / Reviews`) & diff views → **Cursor**
   - Right-column tab rail, sidebar work tree, task detail → **Capy**
   - Issue list & board semantics → **Linear**
3. Write the **context matrix** for conditional controls (e.g., standalone `?section=pulls` vs live thread split-pane with `taskId`; `OPEN` vs `APPROVED` vs `MERGED`; narrow `400px` rail vs full desktop vs `390×844` mobile).
4. Load an external reference before inspecting Mikka: a live reference screenshot, Mobbin screen, or private `mikka-hosted-ui/docs/research/` note. Keep competitor source internals strictly in `mikka-hosted-ui`; public repo notes state product-level conclusions only.

*Done when*: one authority, one context matrix, and one external reference are pinned.

## 2. Capture Rendered Pixels & DOM Geometry via a Fresh Auditor

Separate authorship from review across a real context boundary: dispatch a **fresh auditor** (new subagent or browser pass with zero author rationalizations) on the live compiled/preview UI (`Light` + `Dark`, target desktop + narrow pane/mobile).

Measure and record raw DOM facts — never estimate from `.tsx` source:

- **Typography**: `getComputedStyle(document.body).fontFamily` (Apple native stack `-apple-system, BlinkMacSystemFont, "SF Pro Text", ...`) and computed `fontSize` across headers, body, metadata, `<pre>`/`<code>`, and icons.
- **Alignment & Rhythm**: `getBoundingClientRect()` left ΔX (`<= 1px` for flush-left stacked peers such as turn row vs tool summary) and vertical gap ΔY.
- **Single-Row & Zero-Clipping**: tab strips have `new Set(tabs.map(t => Math.round(t.top))).size === 1`; toolbar/header text has `scrollWidth <= clientWidth + 1`, zero single-letter slivers or `f...` truncation, zero overlaps, and zero double nested scrollbars.
- **Real Interaction**: click every visible action, badge, popover link, tab, menu, and diff expand bar (`^ / v` unmodified lines). Record the observed post-click state (internal links stay in-app; expand buttons render real hidden lines).

Save screenshots and **inspect every screenshot image directly** before writing any verdict.

*Done when*: every screenshot is visually inspected, raw geometry is recorded, and every primary interaction is clicked and observed.

## 3. Build the Zero-Base Element Provenance Table

Enumerate **every visible element** on the rendered screen: header chips, branch/status pills, tabs, toolbar items, banners, card buttons, label walls, prefixes (e.g., `Run command ·`), status lines (e.g., `已完成`), and empty/unlinked notices.

Assign exactly one verdict per element:

| Verdict | Meaning |
| --- | --- |
| `KEEP (Ref)` | Present in the pinned reference product's matching screen **and** matching context. |
| `KEEP (Owner)` | Explicitly approved by Alex (cite date and decision). |
| `MISSING (Ref)` | Core affordance present in the reference (e.g., expandable unmodified lines, `View PRs`, running indicator) that is absent or half-wired in Mikka. |
| `CONTEXT-LEAK` | Valid in one context (e.g., `Add to Chat` on unresolved comments in a live thread split-pane) but rendered in an invalid context (standalone `?section=pulls` or `APPROVED` reviews). |
| `HALLUCINATED` | Absent from the reference and unapproved by Alex (explanatory banners, label walls, redundant prefixes, orphan status lines, invented buttons). |
| `STALE-RULE` | Existing Mikka comment, doc, or test defending a `HALLUCINATED` / `CONTEXT-LEAK` element without external reference or owner sign-off. |

**Anti-Rule-Poisoning Law**: Existing Mikka code, inline comments ("intentionally kept/dropped"), fixtures, or tests **never** qualify as provenance. When an existing test or rule defends an unproven element, mark it `STALE-RULE` instead of defending it. Prefer **silent absence** over explanatory banners when a capability is unavailable in the current context.

*Done when*: 100% of visible elements on the screen are accounted for in the table with zero rationalized keeps.

## 4. Separate Decisions From Implementation

Split findings into two tracks:

1. **Unambiguous defects (fix immediately)**: broken clicks, wrong font stack, clipped/wrapped controls, ΔX/ΔY misalignment, double scrollbars, or clear violations of already-confirmed decisions.
2. **Semantic add/remove & `STALE-RULE` calls (confirm first)**: deleting `HALLUCINATED` elements, adding `MISSING (Ref)` controls, or reversing an existing test/rule. Present these in a compact decision table (`Element | Current | Proposed | Reference`) for Alex's sign-off before editing code or rules.

*Done when*: Alex approves every semantic add/remove or rule change (or all items were already explicitly pre-approved).

## 5. Fix, Lock Invariants, and Re-Inspect Second-Pass Pixels

1. Implement minimal root-cause fixes.
2. Add **negative regression assertions** only for high-confidence invariants and confirmed boundaries (e.g., `0` `add-to-chat` buttons on standalone `?section=pulls`; `1` unique `top` across narrow PR tabs; Apple native `fontFamily`; no orphan leading status line). Lock invariants and confirmed bans — avoid locking speculative UI additions.
3. Run affected static/unit checks, re-capture live screenshots for every modified view, and **visually inspect the second-pass screenshots** until every measured gate turns green.

*Done when*: all checks pass and every previously red visual/DOM gate is verified green on fresh screenshots.

## Required Report Format

Every review response using this skill must output:

1. **Surface & Authority**: route, viewport/theme, pinned authority, external reference used.
2. **Measured Geometry & Click Proof**: exact DOM values (font, ΔX, ΔY, tab rows, clipping, click results) with pass/fail.
3. **Element Provenance Table**: `HALLUCINATED`, `CONTEXT-LEAK`, `MISSING (Ref)`, and `STALE-RULE` rows first, followed by `KEEP` rows with explicit `Ref` or `Owner` citations.
4. **Decision Table & Screenshots**: items requiring Alex's sign-off (if any) plus clickable links to every inspected screenshot.
