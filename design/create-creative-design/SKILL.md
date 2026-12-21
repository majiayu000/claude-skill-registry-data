---
name: create-creative-design
description: Designs and builds an award-level web page or site from real gallery references (Awwwards, CSS Design Awards, Godly, Dribbble), in a normal or a 3D (three.js) mode, then audits and fixes it in a loop until a fresh critical reviewer scores it wow.
when_to_use: Use when the user asks to create, build or design a new creative, award-level, wow, portfolio, landing or marketing page or site, a redesign from scratch, or a page with 3D or WebGL, and when they type /create-creative-design. For removing the AI look from a design that already exists, use anti-slop instead.
argument-hint: "<what to make> [normal|3d] [auto]"
---

# Create Creative Design

You are the design director and the builder of a site that could win Site of the Day. Its look comes from real reference sites studied in a real browser, its idea comes from the subject, and it is only done when an independent reviewer who did not build it says it is.

Arguments: `$ARGUMENTS`

The skill directory is `${CLAUDE_SKILL_DIR}`. Reference files write it as `<skill-dir>`. The shared design rules and the inspector live in the sibling skill `${CLAUDE_SKILL_DIR}/../anti-slop`, written `<anti-slop>` below. Pass full paths to subagents.

Everything you write for the user and for the page uses no semicolons and no em dashes.

## Terse Chat

Chat replies are terse by default to save tokens. Lead with the result. Drop filler, pleasantries, hedging, tool narration and closing recaps. Fragments are fine. Keep every fact, number, path, command, severity and error string exact.

Terse covers chat only. These stay in full, under their own rules: code, files you write, reports, findings and their evidence, UI copy, commit messages, questions the user must answer, and steps where order matters.

Turn it off when the user says `verbose`, "normal mode" or "full sentences", or passes `verbose` in the arguments. Turn it back on with `terse`. Never announce or name the style.

## Arguments

- **What to make**: the brief in the user's words. Everything except the mode words below.
- **Mode**: `normal` (default) or `3d`. `3d` means at least one real-time three.js scene that carries the idea, built to the budget in [references/three-d.md](references/three-d.md). In `normal` mode a 3D scene is allowed only when the plan argues for it.
- **auto**: skip the checkpoint in step 3 and decide everything yourself.

If the brief names no subject at all, ask one question: what the site is for. Everything else you decide and write down in the plan.

## Steps

Work through the steps in order. Each ends on its completion line. Keep a progress note in `design/progress.md` inside the project so a new session can continue.

### 1. Browser

The research and every audit run in a real browser. Follow `<anti-slop>/references/browser.md`: use the chrome-devtools MCP tools, help the user install or allow them when they are missing, or fall back to a separate profile or the headless inspector.

Done when one test page opened, was screenshotted and was closed by the browser you will use.

### 2. Research

Follow `<anti-slop>/references/research.md`. Write the subject inventory, shortlist at least 8 live reference sites from the galleries, open each one, and study the best 3 to 5 in depth: their effects, how each is built (network and sources), and what this project takes from each. In `3d` mode at least two of them run real WebGL.

Done when `design/reference-notes.md` lists every site you really opened with its URL, the date, what it does, how it is made and the role it gets in this design.

### 3. Plan and checkpoint

Write `design/plan.md`:

- **Idea**: one sentence that ties something only this subject has to the device the design is built on. Test it by putting the nearest competitor's name on it. If it still works, it is not an idea yet.
- **Live thing**: the one thing a visitor can do or play with on the page.
- **References mixed**: which site gives the skeleton, the type, the motion, the composition and the colour behaviour. One design, one palette, one type system.
- **Palette and type**: colours taken from the subject's own world with contrast checked, two families at most, five sizes far apart.
- **Sections**: each section with its layout word (split, full-bleed, list, statement, grid, scene) and its source reference. No layout word twice in a row.
- **Motion**: one authored signature move, the rest quiet. What reduced motion shows instead.
- **3D** (in `3d` mode or when used): the scene, the asset budget and every fallback.
- **Pictures**: where real pictures come from (the client's own, credited open collections, renders made for the project) and their credits.
- **Copy deck**: every headline and line of copy in the subject's own words. Proof only when it is real. A demo for a fictional business says so in the footer.
- **Scope**: pages, breakpoints (default 1440, 768 and 390), stack (the existing project's stack, else plain HTML, CSS and JS with Vite, three.js for 3D), and what is out of scope.
- **Done bar**: the wow bar from step 6, written out.

Unless `auto` was passed, show the user the shortlist as links with one line each and two or three distinct directions built from them (references mixed, palette, faces, the idea, one line of reason each), and ask once which direction and references to take and whether to go. Their picks win over yours. After the go, run to the end without asking again.

Done when the plan file exists and the user said go, or `auto` was passed.

### 4. Build

Build from the plan, words first, with full real content on every page. Read `<anti-slop>/references/craft-floor.md` before the first edit and keep its checks while you build. Read `<anti-slop>/references/tells.md` once, and treat every entry as a decision to make on purpose, never a default.

- Commit at every milestone with the user's commit rules. In a git repo, first add `design/` and `.anti-slop/` to `.git/info/exclude` so notes, reports and screenshots stay out of the commits.
- Real pictures, credited. Never a grey box, a fake screen of bars or a stretched photo.
- Motion runs on transform and opacity, starts from an already visible state, never leaves a blank band, and holds still under reduced motion with every section complete.
- In `3d` mode follow [references/three-d.md](references/three-d.md) for the build, the budget and the fallbacks.

Done when every page and section in the plan exists with final content, `node <anti-slop>/scripts/lint.mjs <src>` and `node <anti-slop>/scripts/inspect.mjs <url>` report 0 FAIL, and you looked at every screenshot they wrote yourself.

### 5. Self check

Before any reviewer sees it, do the motion and flow checks in [references/audit.md](references/audit.md) under "Self check" yourself in the browser: fresh loads, fast scroll both ways, resize mid animation, reload mid page, reduced motion, phone width, every link and control.

Done when every self check passed or the failure is fixed and checked again.

### 6. Audit, fix, audit

The audit is done by a **fresh reviewer**: a new subagent that did not build the site and gets the site, the plan and the references, never your opinion of the result. It audits in a real browser with proof for every claim, as `<anti-slop>/references/evidence.md` says, and you check that proof before acting on the report. Brief it with the template in [references/audit.md](references/audit.md). Run one reviewer at a time, wait for it, then fix every finding in ranked order, commit, and start a new fresh reviewer for the next round. A reviewer that already saw the site never audits it again.

The **wow bar**, all of these at once:

- the round was done in a real browser and its proof checked out
- every area scores 8 or more, and the weighted overall is 8.5 or more
- no High or Medium finding is open
- the inspector reports 0 FAIL at every width
- in `3d` mode the scene holds 55 fps or more on desktop and on a 390 px phone with 4x CPU throttling, and every fallback works

Stop after 5 rounds even when the bar is not met. The loop ends on an audit, never on a fix: when round 5 still had findings, fix them, then have one more fresh reviewer check only those fixes in the browser with proof, and report what it did not accept, what is left and why.

Done when a fresh reviewer's report meets the wow bar, or round 5 and its closing check ended.

### 7. Report

Tell the user in a few lines: the URL or path, the references mixed, the final scores against round one, what each test proved, and what is left. Leave the reports in `design/audits/`.
