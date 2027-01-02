---
name: review-ui
description: Review UI changes, a page, or a whole app against its design system and craft standards in a read-only critique with ranked findings and exact fixes.
argument-hint: "[diff | path | route] [--register <layout|color|type|motion|copy|a11y|states|i18n|structure>]"
---

## Context

Design system: !`out=$(find . -maxdepth 2 -name AGENTS.md -not -path './node_modules/*' -exec grep -hiE '^(- )?design system:' {} + 2>/dev/null | head -2); d=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | head -4 | tr '\n' ' '); echo "${out:-(no pointer)} ${d:-(no DESIGN.md)}"`

Changed UI files: !`out=$(git diff --name-only HEAD 2>/dev/null | grep -E '\.(tsx|jsx|vue|svelte|css|swift|kt)$' | head -10); echo "${out:-(none)}"`

## Instructions

**The one rule: approval is earned.** Every finding cites the rule it breaks and the exact fix, and nothing passes because it looks fine at a glance. Open [examples/review.md](examples/review.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope** from `$ARGUMENTS`: the uncommitted and branch diff by default, or a path or a route. `--register` narrows the review to one register.
2. **Resolve the governing design system** from the nearest `DESIGN.md` or the `AGENTS.md` pointer, and follow its `extends:` chain. Its rules outrank [references/craft.md](references/craft.md). With no system, judge against the craft rules alone and say so.
3. **Collect the evidence:** the source, and the rendered observations that already exist.
   - An observation counts only while its inputs match the current build: code, route, state and data, viewport, theme, locale, and actions. A matching commit does not identify a tree with staged, unstaged, or untracked changes, so trace each change through its consumers. A change limited to one viewport leaves the measurements at other widths valid.
   - In the report, label each observation by its original locator as reusable, stale, failed (it matches the build and shows a defect), or missing. Request only the stale and missing ones from `verify-ui` when installed, or take them yourself.
   - On web, run `<this skill's directory>/scripts/detail-audit.js` in each page under review once it shows real data, again after each switch or action, and in each viewport the product supports, unless an equivalent result exists. Report its counts beside the screenshot.
   - On native, measure frames, and capture only the app window or an identified simulator.
   - Judge a transition from frames captured while it runs, because overlap and jumps never show in its resting states.
4. **Walk each requested register** over the scope: layout, color, type, motion, copy, accessibility, states, i18n, and structure. Look for these in particular:
   - **Layout:** a row composed by hand instead of the system's row component, a row taller than two lines or with its command on its own line, side by side sections without a shared edge, leading marks and trailing values outside a reserved column, a conditional element that does not reserve its space, and a line or box where whitespace would do. Measure alignment from bounding boxes. Compare the distance from a heading to its content with the distance to the preceding group, again after wrapping, and name which component owns the space to correct.
   - **Motion:** a switch within the same scope that blanks or flashes a skeleton, a new title or action over stale data, and private content kept after an account or access change.
   - **Copy:** list every string that is not a label or a value (footers, subtitles, meta facts, hints, popovers, badges, units, card summaries). Keep one only when the person would decide or act differently without it.
     - Report a removable string as delete, never as a shorter rewrite or a move to a footer, because shortening a sentence the person never needed keeps its cost. Name the design change that makes it unnecessary: a clearer label, a better default, the state shown as data, or a verb on the one row that can act.
     - A sentence repeated across rows, or restating the list beside it, is one finding.
   - **I18n,** when the product ships more than one locale: walk each locale in scope and list each one not reviewed.
     - Trace every string in another language to its origin before judging it. A hardcoded string, a catalog fallback, the component kit's own copy, and a server sentence are findings with different fixes. A brand, a code, or something a person wrote is correct as it stands.
     - Judge wording for the region, not only the language, and quote the current string with its replacement. Mark a replacement you cannot confirm from the product's glossary or established regional usage as needing a native reviewer.
   - **Structure:** the same data or command on two surfaces, a page or tab that answers no question of its own, and a command on a surface that does not own it. The fix is a merge or a deletion, not a restyle.
5. **Record each finding** with its `file:line`, the rule quoted from the system or [references/craft.md](references/craft.md) or the named standard it breaks, the fix with its exact value or token, and its severity. For a missing state, the fix says what the user sees and can do in each one:

   | Severity | Meaning |
   |---|---|
   | **blocking** | Breaks a system rule, an accessibility requirement, or a state the user can reach |
   | **should-fix** | Breaks a craft rule with a visible cost |
   | **polish** | A refinement |

   When a finding repeats across files and a match can catch it (a raw color, a radius off the scale, a banned property), report it once with every site, and propose it as a check for the system (`design-system` when installed).
6. **Give the verdict.** Separate what you saw rendered, what you read only in source, and what you could not check, and report a register you did not review as not reviewed. Withhold approval while a blocking finding remains, or while evidence the verdict needs is missing. Separate page captures cannot certify integration, so say that the owner still walks the assembled product across pages.

### Rules

- Never invent a taste rule for the user's system. A preference the system does not state is a craft finding at most, cited to the craft reference.
- The review is read-only: it changes no files and starts no build or sweep.
