---
name: sweep-ui
description: Polish a whole app until nothing is left to point out, or find every screen, sheet, dialog, window, and state a redesign has not reached yet, including the ones behind a button, a menu, an error, or a first run.
argument-hint: "[app | path] [--report]"
metadata:
  requires: "verify-ui"
---

## Context

Design system: !`out=$(find . -maxdepth 2 -name AGENTS.md -not -path './node_modules/*' -exec grep -hiE '^(- )?design system:' {} + 2>/dev/null | head -2); d=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | head -4 | tr '\n' ' '); echo "${out:-(no pointer)} ${d:-(no DESIGN.md)}"`

UI stack: !`out=$(git ls-files 2>/dev/null | grep -oE '\.(swift|tsx|jsx|vue|svelte|kt|dart)$' | sort | uniq -c | sort -rn | head -4 | tr '\n' ' '); echo "${out:-(none)}"`

Routes: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)(router|routes)\.(t|j)sx?$|/pages/[^/]+\.(t|j)sx$|/app/.+/page\.(t|j)sx$' | head -12 | tr '\n' ' '); echo "${out:-(none found)}"`

## Instructions

**The one rule: account for every reachable surface, fix defects at their source, and remeasure every affected consumer. Ask only about removing capabilities, once, at the end.** A great sweep ends when a fresh measurement of every surface is clean or a finding is accepted by name. Open [examples/sweep.md](examples/sweep.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** `$ARGUMENTS` holds the scope (the whole app by default, or a path) and `--report`, which runs steps 2 to 7, edits nothing, and goes to step 13. Run `date` at each step, and say so when a step passes twice its share of the estimate.

2. **Resolve the governing design system**: the nearest `DESIGN.md` or the `AGENTS.md` pointer, then its `extends:` chain. List the components, styles, and modifiers its UI module exports, each with the pattern it owns. With no system, sweep for consistency between surfaces instead.

3. **Inventory every surface from the code, not the navigation**, with the presenters in [references/surfaces.md](references/surfaces.md). For each one record the file and line that presents it and the path a person takes to reach it, or how to force it. Then tell the user the size (surfaces times states) and a time estimate. The inventory includes:
   - The empty, loading, error, permission denied, offline, first run, and deleted record branches of each surface.
   - Pages that only some data sources unlock, reached in an account that has them.
   - Every client of the product that renders the pattern (web, desktop, mobile, a marketing site sharing the kit).

4. **Inventory the language** when the product ships more than one locale: everything that speaks to the person outside the translated pages, from the Language section of [references/surfaces.md](references/surfaces.md), with the source each one takes its locale from.
   - Equal key counts hide keys that every catalog lacks, so enumerate dynamic values, search for text outside the catalogs, and compare the key sets, placeholders, and plural branches per locale.
   - Give a concrete trigger and the expected localized result for each affected surface and client.
   - Build a term table from every client, email, and server message: the concept, the term per locale (approved by a glossary, else proposed and marked so), and each variant with where it appears. Two source words for different actions (delete and remove) stay two terms.

5. **Keep the evidence that still holds.** Mark each existing capture **reusable** when it matches the current build (revision plus a fingerprint of staged, unstaged, and untracked changes), route or screen, state, data, viewport or device, theme, locale, and actions; **currently failing** when it matches and shows a defect; **stale** when a change you can name touched one of those inputs; and the rest **never taken**. A capture covers only the state it shows.

6. **Measure what is stale or never taken**, on real data.
   - **Web**: send only these gaps to `verify-ui`, with the detail audit after load and after each switch, in each viewport the product supports. Trust a clean audit only once the surface shows its real data, because a blank page also passes.
   - **Native**: drive it through platform accessibility actions, measure frames and hit areas against the system's Measured lines, and capture only the app window or the simulator identified by UDID.
   - **A surface that cannot be opened** is judged from code and marked so.

7. **Judge every surface** with the questions in [references/questions.md](references/questions.md). Record each finding with the measured value or the question it fails and the rule it breaks. Mark the surface **on system**, **off system** (it shows the signals in [references/surfaces.md](references/surfaces.md)), **partial** (system components mixed with those signals), or **duplicate** (the same question or command as another surface).

8. **Classify the fixes before writing any**, and make them in this order, because a shared fix closes many findings at once:
   - **component**: the defect lives in a shared component. A string inside the kit or a surface outside the locale provider belongs here.
   - **pattern**: several surfaces build the same thing by hand, so author or extend one component and migrate them. A term that varies is one pattern fix across all catalogs and clients: take the glossary's term, else propose the one most surfaces use, and keep catalog keys, machine values, and API codes as they are.
   - **structure**: two surfaces answer the same question, or a surface answers none, so merge or delete.
   - **surface**: only one surface is wrong.

9. **Fix without asking** every defect whose fix keeps what the product can do: layout, grouping, hierarchy, copy, which facts a row shows, a stored value migrated with its wording. Work in batches with disjoint files, and do not stop mid loop for an answer.
   - A change that would remove a capability (a command, a setting, a view of data no other surface shows) becomes a question for the end. Keep the capability until the user answers.
   - A fact the code in hand does not show (a component's props, a field's name) is a stated assumption with its fallback, never a question.

10. **Remeasure after each batch.** Audit every direct and indirect consumer of what changed again on real data, across clients and hidden presenters, until each surface is clean, passes its questions, and is on system. A plan made without access to the app names these audits and this stopping condition.
    - A batch that leaves a count unchanged or higher is reverted or fixed before the next one.
    - Accept a remaining finding by name with its reason (data the product does not own, a label that repeats by design) only after trying the fix its Measured line or question names.

11. **Turn each signal a match can catch into a check** for the system (`design-system` when installed, else the repository's own lint or UI check script). A copy or wording rule also covers the strings the server sends and the rows already stored, migrated in the same change.

12. **Review the assembled surfaces** against the design system (`review-ui` when installed) and resolve its blockers. Then walk a real task across pages yourself, through an action and back, and check that data and selection carry through; separate page captures leave this journey unverified. When you contribute to another workflow, return coverage, defects, and omissions to its owner instead, and never invoke the calling workflow.

13. **Report** in the shape of the example, after one run of the repository's full verification when you lead an implementation. It carries the audit counts per surface and the actions per main task before and after, what was judged from code, the accepted findings, and each gap with the check still needed. Ask about the proposed capability removals together; when there are none, answer a request for user input with `No decision needed`.

    `--report` and a handoff to another owner list the remaining work in three sections, in this order:
    - **Current build**: the stale and never taken measurements to collect before changing anything, each with its exact trigger and measurement method.
    - **After the fix**: the shared correction, and every affected consumer to remeasure, including the original failure.
    - **Final journey**: the connected round trip the integration owner must walk personally after assembly, audit, and design review.

### Rules

- In a list, replace a raw ID or a repeated category with useful context, or omit that secondary line when there is none. Keep a useful identifier reachable in details or a copy action.
- Leave the tree uncommitted.
