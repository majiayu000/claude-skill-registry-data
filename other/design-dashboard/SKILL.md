---
name: design-dashboard
description: "Design or redesign an admin, ops, or customer dashboard in the repository's own design law, from a measured diagnosis to a verified build, or decide what a page or screen shows and in which chart form when it is text heavy or under-visualized."
argument-hint: "[app-or-page] [reference-path-or-url...] [--analysis] [--restore] [--observability]"
metadata:
  requires: "design-system"
---

## Context

Design law in the tree: !`top=$(git rev-parse --show-toplevel 2>/dev/null || pwd); out=$(find "$top" -maxdepth 5 \( -name node_modules -o -name .claude -o -name .git \) -prune -o \( -iname AGENTS.md -o -iname CLAUDE.md -o -iname design.md \) -print 2>/dev/null | xargs grep -liE 'design (contract|law)|type sizes|line budget|form follows' 2>/dev/null | head -5); echo "${out:-(none)}"`

Kit, shared, and chart directories: !`out=$(find . -name node_modules -prune -o -type d \( -iname ui -o -iname shared -o -iname charts \) -print 2>/dev/null | grep -v node_modules | head -6); echo "${out:-(none)}"`

Density audit: !`out=$(d="${CLAUDE_SKILL_DIR}"; node "${d:-$HOME/.agents/skills/design-dashboard}/scripts/density.mjs" . 2>/dev/null | head -24); echo "${out:-(density script unavailable)}"`

Routes: !`n=$(find . -name node_modules -prune -o -name 'page.tsx' -print 2>/dev/null | grep -v node_modules | wc -l | tr -d ' '); echo "$n page.tsx files"`

## Instructions

**The one rule: nothing is drawn that was not measured or read from real data.** Decide what a screen shows before how to draw it, and let the repository's contract, never this skill's taste, name the sizes, rules, and hues.

### Process

1. **Scope the run.** `$ARGUMENTS` holds the app or page path (by default the dashboard the conversation names), the reference paths or URLs the user named as style sources, and the flags. Confirm the worktree and branch before any edit. Then tell which ask this is:
   - **Content**: what a page shows or which charts belong on it, which removed charts come back (`--restore`), or a surface in a telemetry tool such as Axiom or Grafana (`--observability`). Do steps 3, 5, and 7, and end at the grammar artifact. If the user then asks for the build, continue from step 9 with the chart kit as the core, or by [references/observability.md](references/observability.md) in a telemetry tool.
   - **Redesign**: every step. `--analysis`, or an ask for analysis, ends the run at the blueprint.
2. **Size the run and keep a clock on it.** From the Routes and Density audit probes, name the run's shape (blueprint only, core plus an exemplar page, or the full redesign in waves) and give the user an estimate in minutes for each phase: diagnosis and blueprint, core, page waves, browser pass. Run `date` now and as each phase or wave ends, and print the elapsed time beside the estimate. When a phase passes twice its estimate, say why and re-size the rest.
3. **Frame the job in one paragraph** before touching layout: the audience, the question each screen answers, and whether the dashboard's job is Decide (queues, approvals, actions) or Read (knowledge the product produced).
   - A surface that is only aggregates is a proof page, never a destination.
   - Two screens that answer the same question merge, and a screen that answers none goes. The blueprint lists each merge and deletion for approval, because a redesign that keeps every screen only restyles its redundancy.
   - A product whose value lands elsewhere (in GitHub, in a chat) gets a control surface built for a sixty second visit, never a destination optimized for time on page.
4. **Diagnose in measurements**, and cite `file:line` for every defect.
   - **Density.** The Context probe stops after 24 lines, so run `node <this skill's directory>/scripts/density.mjs <app-path>` for the whole table. Measure by hand what it cannot: rows per screen at 1440 wide on the busiest list, hairlines in the busiest panel, and the distinct type sizes actually rendered.
   - **Five layers.** Information architecture, URL state (a copied URL reproduces the view or it does not), page templates, visual language, and duplicated presentation logic.
   - **Existence.** Delete, rather than restyle, a view drawn against an endpoint that does not exist or a table that is empty in production. Name dead chart code and discarded query results.
5. **Read the law before drawing**, down the discovery ladder in [references/contract.md](references/contract.md). Study each named reference for one contribution, stated as take and not-take (`mirror-reference` when installed). Interpret an ambiguous reference name in the blueprint's reference table instead of asking about it first.
6. **Settle the structure** against the Frame, URL state, Detail grammar, and List grammar rows of the same file, and an internal console also against [references/console-access.md](references/console-access.md). A public or anonymous view that shows more than the signed-in console is a defect.
7. **Decide the content** by [references/content.md](references/content.md): prove each metric real, catalog it, and choose its form by the question it answers, before naming any chart library or component. Replace a form that draws nothing readable at the production values: where most entities sit near zero, a share bar becomes the absolute quantity, a log scale, or a rank.
8. **Write the blueprint** per [references/blueprint.md](references/blueprint.md), then stop for the user's reply. Open [examples/blueprint-excerpt.md](examples/blueprint-excerpt.md) first, and check the draft against [examples/rejected.md](examples/rejected.md). One reply approves it or delegates its open decisions, and no code changes before that reply.
9. **Build the core first and alone**: tokens, the compact kit exemplars with unchanged prop APIs so that call sites do not change, the shared primitives (page shell, section, key/value row, stats grid, entity header, copyable id, filter bar, empty state, confirm dialog), and the contract, written as step 14 says. The core passes typecheck, lint, and format before any page changes.
10. **Fan out the pages** as parallel packages on top of the verified core: one exemplar page first, breadth pages next, detail and trace pages last.
    - Each brief names its files, the exemplar page and contract paths, the files sibling packages have in flight, and its verification command. The uncommitted core goes into each worktree as an applied and staged patch.
    - Each package returns the revision and uncommitted changes it was checked on, the routes, states, and themes it observed with their measurements or captures, and what it omitted. It starts no dashboard run or product sweep of its own.
    - One owner merges the packages into the main tree one at a time, with a typecheck after each. A package past its budget is ended and dispatched again smaller, never waited on.
11. **Verify the assembled dashboard in a browser** (`verify-ui` when installed). Keep a package's observation only when none of its inputs changed in the merge, the shared shell, tokens, and queries included.
    - Before judging a list or chart page on thin staging data, seed many entities, id spellings, and outcome mixes through the app's own seed script or `inspect-db --write` against the staging connection named by host, never production.
    - Cover, in order, with the console watched throughout: the overview, a list with filter, sort, and paging, a detail page, the command palette, a create form, both themes, and a narrow viewport. Charts also get the checks that end [references/forms.md](references/forms.md). Open every overlay, diff every custom property a migration touched, and prove an alignment claim with measured pixels.
    - Grep for a destructive action outside the confirm dialog and for a hand-rolled control the kit has.
    - Judge the result against the contract (`review-ui` when installed) and resolve the blockers.
12. **Walk the journey yourself** on the final build, in one session with real data, because separate package screenshots cannot prove it. From the overview, filter, sort, and page through a list, open a result, check its identity and values, then go back and check that filters, sort, and page survive. Without this walk, withhold integration signoff.
13. **Polish on the user's feedback**, fixing at the shared component and in every instance in the app. A pasted bracketed component stack is a locator: resolve it to its file and line. Put labels back when compression reads as broken. A defect that recurs becomes a contract rule on its second occurrence.
14. **Write the contract through `design-system`**, as imperative rules for the next surface, each with its conditions and exceptions.
    - Leave out page, component, and token inventories, page descriptions, example data, incidental empty states, and counts, because a contract that lists surfaces changes with every page. Name a kit component only as the file that proves a rule, never with what it draws.
    - A decision the user's other products share goes to the system the app extends, and one only this app makes goes to its `DESIGN.md`. The app's `AGENTS.md` gets only one `Design system:` pointer, and an older design contract section there moves to `DESIGN.md`.
15. **Hand off** with the blueprint link, the surfaces not verified, each delegated decision with the choice made, and any page that missed its density target with the cause. Leave the changes uncommitted unless asked to commit (`commit-changes` when installed) or ship (`ship-pr` when installed).

### Rules

- Never delete a category of view because one use of it failed. Split the category and decide each use.
- Hidden navigation, tabs, and badges are a courtesy, never a guard. The data layer enforces access.
