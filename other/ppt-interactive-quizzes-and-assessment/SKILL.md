---
name: ppt-interactive-quizzes-and-assessment
description: >-
  Builds interactive PowerPoint quizzes, self-paced assessments, rating apps,
  live audience leaderboard games, click-to-reveal guessing games, and branching
  decision decks using native Triggers, color-coded Emphasis feedback, hidden
  feedback slides with Last Slide Viewed, 2-slide game-show reveals, silhouette
  shape hiding, ClassPoint live polling, and Canva branching links. Use when
  designing e-learning checks, training assessments, classroom games, or
  branching presentations.
---

# PowerPoint Interactive Quizzes & Assessment

Create engaging, cheat-proof quizzes, assessment/rating tools, branching scenarios, and live leaderboard games inside PowerPoint (plus no-code Canva branching) using **Triggers**, **Selection Pane**, **Hidden Feedback Slides**, **Silhouette Masking**, and **ClassPoint** live polling.

## When to Use This Skill
- Building **self-paced multiple-choice quizzes** with Red/Green color-coded Trigger feedback and a locked `Next` button.
- Creating **PDF-safe branching quizzes** using **Hidden Feedback Slides** and the universal `Last Slide Viewed` return link.
- Designing **interactive assessment/rating apps**, self-check scorecards, and rubric selectors inside PowerPoint.
- Running **live classroom or workshop quizzes** with countdown timers, response bar charts, **leaderboards**, and CSV analytics export (**ClassPoint**).
- Producing **2-slide Game-Show Hexagon reveals** or **Click-to-Reveal silhouette guessing games**.
- Building shareable **branching decision decks** in PowerPoint or **Canva**.

## Progressive Disclosure Reference
- [Triggers, Quizzes, Assessment Apps & Branching Systems](./references/triggers-and-assessment-systems.md) — Step-by-step builds with official English Ribbon paths, exact timings, Selection Pane naming conventions, silhouette masking, ClassPoint setup, and Canva branching recipe.

## Universal Language & Script Execution
Build quizzes, assessments, feedback loops, and live polls natively in **any language and script worldwide**, adapting layout mechanics as well as copy:
- **RTL Scripts (Arabic, Hebrew, Persian, Urdu):** Mirror answer-option grids (right-to-left reading sequence), align feedback banners and progress indicators to the trailing edge, place mastery-gated **`Next`** buttons on the **bottom-left** (leading exit for RTL), and isolate embedded LTR formulas, acronyms, numerals, or code snippets cleanly. Set native RTL paragraph direction (`rtl="1"`) and complex-script fonts; avoid `Morph: Characters` on cursive titles.
- **CJK, Indic, Cyrillic, Greek & Southeast Asian Scripts:** Pair native display/body fonts with generous line height (`1.25–1.35×` for CJK, vertical clearance for Indic/Thai diacritics), verify localized option markers (e.g., `A–D`, `1–4`, or target-script letters), and size option cards for `20–35%` expansion on longer languages (German, French, Russian).
- **Locale-Safe Trigger Naming & Click Paths:** Keep **`Selection Pane`** object IDs in clean ASCII (`Wrong_A`, `Correct_B`, `Btn_Next`, `Rate_1..5`) so triggers remain portable across localized PowerPoint installs, while localizing all visible labels, rubrics, and `"Try Again"` / `"Continue"` prompts. Show canonical **English Ribbon paths** alongside the user's localized PowerPoint UI labels.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building any quiz, scorecard, or branching assessment, run a concise **single-round discovery interview** (max 6 questions, in the user's language) with clear recommended defaults:

| # | Question | Recommended Default |
| :--- | :--- | :--- |
| 1 | **Assessment format?** (self-paced Trigger quiz, PDF-safe Hidden Feedback Slides, 2-slide Game-Show Hexagon reveal, interactive Rating/Scorecard, silhouette click-to-reveal, live ClassPoint poll/leaderboard, or Canva branching deck) | Self-paced Trigger quiz with color-coded feedback + locked `Next` |
| 2 | **Question count, options & mastery gating?** (number of questions, choices per item, linear vs. scenario branching, lock `Next` until right?) | 5–10 questions, 4 options each, `Next` locked until correct answer |
| 3 | **Feedback, retries & timing?** (inline Red/Green fill vs. reusable Hidden Feedback Slide + `Last Slide Viewed`, explanation callout, timer, or leaderboard/CSV export) | Inline Emphasis fill + brief explanation + unlimited retries (no timer) |
| 4 | **Delivery platform & audience?** (Windows desktop PowerPoint, Mac, PowerPoint Online, mobile/Canva link, or projected room) | Desktop PowerPoint (`Shift + F5`); note ClassPoint requires Windows desktop |
| 5 | **Visual aesthetic & accessible palette?** (bright editorial classroom, executive scorecard, playful game-show, high-contrast WCAG, brand hex codes) | Clean light studio canvas + neutral option cards + accessible Green/Red/Icon feedback |
| 6 | **Language, script direction & option markers?** (language(s), LTR/RTL/mixed BiDi, marker style `A–D` vs. `1–4`, localized button/feedback strings, font stack) | Match user's prompt language with native font stack and mirrored RTL flow if applicable |

- **Fast-Track Rule:** If the user says **`"use recommended defaults"`** (or provides a complete quiz spec upfront), skip directly to execution after stating your defaults in 3 lines.
- **Pre-Build Confirmation Brief:** Present the confirmed question count, trigger/feedback architecture, platform constraints, color-blind-safe feedback palette, and language/script direction before generating slides.

## Quiz & Assessment Architecture Selector
| Need | Architecture | Key Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Self-paced single-slide check | Color-Coded Trigger Quiz | `Emphasis > Fill Color` + locked `Btn_Next` | Wrong flashes red; right turns green & pops `Next` |
| PDF-safe / e-learning loop | Hidden Feedback Slides | `Hide Slide` + `Try Again > Last Slide Viewed` | Zero stray clicks; universal reusable feedback loop |
| Presenter-led live quiz | 2-Slide Game-Show Hexagon | Entry staggered `Fade`; Reveal `Fill + Line Color` | Dramatic staggered options, then Red/Green reveal |
| Score/readiness self-check | Interactive Rating / Scorecard | Grouped rating pills + `Trigger` reveal bands | Selecting 1–5 highlights active choice & feedback tier |
| Live audience + rankings | ClassPoint Polling + Leaderboard | Desktop add-in `Multiple Choice` + `Leaderboard` | Live bar chart, countdown timer, rankings & CSV export |
| Visual icebreaker / flashcard | Click-to-Reveal Silhouette | Top copy `Brightness: -100%` + paired `Fade` triggers | Clicking black silhouette reveals photo; click again hides |
| Cloud-shared decision tree | Branching Deck (Canva / PPT) | Invisible overlays + locked page jumps | Interactive scenario tree with zero small-target clicks |

## Core Build Workflow
1. **Rename Everything First:** Open `Home > Select > Selection Pane` (`Alt + F10`) and name every trigger object cleanly (`Wrong_A`, `Correct_B`, `Btn_Next`, `item_front`, `item_back`, `Rate_1..5`).
2. **Disable Linear Advance:** On every quiz/assessment/branching slide, uncheck `Transitions > Timing > Advance Slide > On Mouse Click`.
3. **Separate Choice Hit Zones:** Use individual shapes or text boxes per answer option—never one multi-line text box.
4. **Stack Companion Animations Cleanly:** Always click **`Animations > Add Animation`** when stacking a second effect, and drag companion reveals (like `Btn_Next`) directly under the winning Trigger with **`Start: With Previous`**.
5. **Test Failure Paths:** Enter `Shift + F5` and deliberately click empty slide background, wrong choices repeatedly, and `Try Again` loops before delivering.

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban garish neon-green/electric-red boxes over dark-navy gradients, inconsistent option-card sizes, clipped text labels, color-only right/wrong cues (always pair **color + icon/label** for color-blind accessibility), and tiny bare text links in branching decks. Enforce crisp WCAG `>= 4.5:1` contrast, uniform padding, and clean alignment.
- **Post-Build Verification Checklist:**
  1. Run **`Shift + F5`** and deliberately test **empty background clicks** (`Advance Slide > On Mouse Click` disabled), **every wrong choice repeatedly**, and every **`Try Again` / `Last Slide Viewed`** return loop.
  2. Verify mastery-gated `Next` stays hidden until the correct trigger fires, and confirm stacked animations were added via **`Animations > Add Animation`**.
  3. Confirm feedback slides are marked **`Hide Slide`** so linear stepping never leaks answers.
  4. For silhouette guessing games, double-check paired click-to-hide / click-to-reveal toggles and test 2 duplicated items.
  5. Audit script shaping, RTL/LTR option sequence, diacritic clearance, and platform rules (never assume ClassPoint runs in PowerPoint Online).
- **Multi-Skill Handoff:** When an assessment needs full Slide Master branding, custom zoom menus, spinning reward wheels, or programmatic slide generation, coordinate via [powerpoint-studio-orchestrator](../powerpoint-studio-orchestrator/SKILL.md).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** rename answer buttons, covers, and rating targets in `Selection Pane` (`Alt + F10`) before opening the `Trigger` dropdown.
- **ALWAYS** use **`Animations > Add Animation`** (not the main gallery) when applying a second animation to the same object (e.g., `Exit > Fade` + `Entrance > Fade` on silhouette covers).
- **ALWAYS** right-click quiz feedback slides and choose **`Hide Slide`** so linear clicking never leaks answers.
- **ALWAYS** link every `"Try Again"` button on a reusable Wrong slide to **`Insert > Action > Mouse Click > Hyperlink to: Last Slide Viewed`**.
- **ALWAYS** duplicate silhouette guessing-game pairs (`Ctrl + D`) *after* wiring triggers—PowerPoint copies all trigger relationships intact, then just right-click → `Change Picture`.

### NEVER DO
- **NEVER** leave `Advance Slide > On Mouse Click` enabled on quiz or branching slides—stray clicks let learners bypass questions or expose hidden answers.
- **NEVER** leave the `Next` button visible without tying its Entrance animation to the correct-answer Trigger (when mastery gating is intended).
- **NEVER** combine entry and answer-reveal animations on one presenter-led slide without triggers, or the answer may flash prematurely on click 1.
- **NEVER** try running the **ClassPoint** desktop add-in inside PowerPoint Online (requires Windows desktop PowerPoint).
- **NEVER** put small bare text links in branching Canva decks—cover each target zone with a transparent `No Color` rectangle overlay.
